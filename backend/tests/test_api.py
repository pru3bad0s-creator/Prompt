from fastapi.testclient import TestClient
from app.main import app
from app.db import SessionLocal
from app.models import Prompt, Thread

client = TestClient(app)

def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"

def test_prompt_create_and_list():
    created = client.post("/api/prompts", json={
        "title": "Prueba de integración",
        "content": "Actúa como asistente técnico y responde con evidencia.",
        "category": "Desarrollo",
        "tags": ["qa"]
    })
    assert created.status_code == 201
    prompt_id = created.json()["id"]
    listed = client.get("/api/prompts", params={"q": "integración"})
    assert listed.status_code == 200
    assert any(item["id"] == prompt_id for item in listed.json())
    db = SessionLocal()
    try:
        db.query(Prompt).filter(Prompt.id == prompt_id).delete()
        db.commit()
    finally:
        db.close()

def test_import_thread_classify_and_generate_without_provider():
    imported = client.post("/api/import", json={
        "filename": "hilo-prueba.json",
        "content": '[{"role":"user","content":"Tengo un error de Python en mi API"}]'
    })
    assert imported.status_code == 201
    thread_id = imported.json()["id"]
    assert imported.json()["category"] == "Desarrollo"

    listed = client.get("/api/threads")
    assert listed.status_code == 200
    assert any(item["id"] == thread_id for item in listed.json())

    generated = client.post("/api/generate", json={
        "question": "Resume el problema",
        "thread_ids": [thread_id],
        "instructions": "Sé breve"
    })
    assert generated.status_code == 200
    assert generated.json()["source_thread_ids"] == [thread_id]
    assert generated.json()["model"] == "sin-configurar"
    assert "no se generó" in generated.json()["answer"]

    db = SessionLocal()
    try:
        db.query(Thread).filter(Thread.id == thread_id).delete()
        db.commit()
    finally:
        db.close()

def test_import_rejects_unsupported_file():
    response = client.post("/api/import", json={"filename":"script.exe","content":"x"})
    assert response.status_code == 422
