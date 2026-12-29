import json
from pathlib import Path
from fastapi.staticfiles import StaticFiles
from fastapi import FastAPI, Depends, HTTPException, Header
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from sqlalchemy import select, or_
from .config import settings
from .db import Base, engine, get_db
from .models import Prompt, Thread
from .schemas import PromptCreate, PromptOut, ImportRequest, GenerateRequest, GenerateOut
from .services import classify, normalize_import, generate

Base.metadata.create_all(bind=engine)
app = FastAPI(title=settings.app_name, version="0.1.0")
app.add_middleware(CORSMiddleware, allow_origins=[x.strip() for x in settings.cors_origins.split(",") if x.strip()], allow_credentials=True, allow_methods=["GET","POST"], allow_headers=["Content-Type","X-AI-API-Key","X-AI-Base-URL","X-AI-Model"])

@app.get("/health")
def health():
    return {"status":"ok", "service":settings.app_name}

@app.get("/api/prompts", response_model=list[PromptOut])
def list_prompts(q: str | None = None, category: str | None = None, db: Session = Depends(get_db)):
    stmt = select(Prompt).order_by(Prompt.created_at.desc())
    if q: stmt = stmt.where(or_(Prompt.title.ilike(f"%{q}%"), Prompt.content.ilike(f"%{q}%")))
    if category: stmt = stmt.where(Prompt.category == category)
    rows = db.scalars(stmt).all()
    return [{"id":p.id,"title":p.title,"content":p.content,"category":p.category,"tags":json.loads(p.tags_json),"version":p.version,"created_at":p.created_at} for p in rows]

@app.post("/api/prompts", response_model=PromptOut, status_code=201)
def create_prompt(payload: PromptCreate, db: Session = Depends(get_db)):
    prompt = Prompt(title=payload.title, content=payload.content, category=payload.category, tags_json=json.dumps(payload.tags, ensure_ascii=False))
    db.add(prompt); db.commit(); db.refresh(prompt)
    return {"id":prompt.id,"title":prompt.title,"content":prompt.content,"category":prompt.category,"tags":payload.tags,"version":prompt.version,"created_at":prompt.created_at}

@app.get("/api/threads")
def list_threads(q: str | None = None, category: str | None = None, db: Session = Depends(get_db)):
    stmt = select(Thread).order_by(Thread.created_at.desc())
    if q: stmt = stmt.where(or_(Thread.title.ilike(f"%{q}%"), Thread.content.ilike(f"%{q}%")))
    if category: stmt = stmt.where(Thread.category == category)
    return [{"id":t.id,"title":t.title,"excerpt":t.content[:240],"category":t.category,"created_at":t.created_at} for t in db.scalars(stmt).all()]

@app.post("/api/import", status_code=201)
def import_thread(payload: ImportRequest, db: Session = Depends(get_db)):
    if len(payload.content) > settings.max_import_chars: raise HTTPException(413, "Contenido superior al límite permitido.")
    try: content = normalize_import(payload.filename, payload.content)
    except ValueError as exc: raise HTTPException(422, str(exc)) from exc
    category, confidence = classify(content)
    thread = Thread(title=payload.filename.rsplit("/",1)[-1][:255], content=content, category=category)
    db.add(thread); db.commit(); db.refresh(thread)
    return {"id":thread.id,"title":thread.title,"category":category,"confidence":confidence}

@app.post("/api/threads/{thread_id}/classify")
def reclassify(thread_id: int, db: Session = Depends(get_db)):
    thread = db.get(Thread, thread_id)
    if not thread: raise HTTPException(404, "Hilo no encontrado.")
    thread.category, confidence = classify(thread.content); db.commit()
    return {"id":thread.id,"category":thread.category,"confidence":confidence}

@app.post("/api/generate", response_model=GenerateOut)
async def generate_response(payload: GenerateRequest, db: Session = Depends(get_db), ai_api_key: str | None = Header(default=None, alias="X-AI-API-Key"), ai_base_url: str | None = Header(default=None, alias="X-AI-Base-URL"), ai_model: str | None = Header(default=None, alias="X-AI-Model")):
    threads = db.scalars(select(Thread).where(Thread.id.in_(payload.thread_ids))).all() if payload.thread_ids else []
    found = {t.id for t in threads}
    missing = sorted(set(payload.thread_ids) - found)
    if missing: raise HTTPException(404, f"Hilos no encontrados: {missing}")
    context = "\\n\\n".join(f"[Hilo ID {t.id} | {t.title} | {t.category}]\\n{t.content}" for t in threads)
    answer, model, warning = await generate(payload.question, context, payload.instructions, ai_base_url, ai_api_key, ai_model)
    return GenerateOut(answer=answer, model=model, source_thread_ids=[t.id for t in threads], warning=warning)


# Serve the compiled React SPA from the same origin after registering API routes.
_frontend_dist = Path(__file__).resolve().parents[1] / "dist"
if _frontend_dist.is_dir():
    app.mount("/", StaticFiles(directory=str(_frontend_dist), html=True), name="frontend")
