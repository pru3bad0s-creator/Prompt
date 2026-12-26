from datetime import datetime
from pydantic import BaseModel, Field, ConfigDict

class PromptCreate(BaseModel):
    title: str = Field(min_length=1, max_length=160)
    content: str = Field(min_length=1, max_length=20000)
    category: str = Field(default="General", max_length=80)
    tags: list[str] = Field(default_factory=list, max_length=30)

class PromptOut(BaseModel):
    id: int
    title: str
    content: str
    category: str
    tags: list[str] = []
    version: int
    created_at: datetime

class ImportRequest(BaseModel):
    filename: str = Field(min_length=1, max_length=255)
    content: str = Field(min_length=1)

class GenerateRequest(BaseModel):
    question: str = Field(min_length=1, max_length=8000)
    thread_ids: list[int] = Field(default_factory=list, max_length=20)
    instructions: str = Field(default="", max_length=4000)

class GenerateOut(BaseModel):
    answer: str
    model: str
    source_thread_ids: list[int]
    warning: str | None = None
