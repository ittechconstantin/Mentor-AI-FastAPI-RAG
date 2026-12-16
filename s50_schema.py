from enum import Enum
from typing import Literal

from pydantic import BaseModel, Field


class Category(str, Enum):
    CV_PORTOFOLIU = "CV si portofoliu"
    INTERVIU = "Interviu"
    NEGOCIERE = "Negociere"
    ROLURI = "Roluri IT"
    LA_JOB = "La job"
    ALTELE = "Altele"

class GuideCreate(BaseModel):
    titlu: str=Field(min_length=3, max_length=200)
    categorie: Category
    continut: str=Field(min_length=50)


class ChatMessage(BaseModel):
    role: Literal["user", "assistant"]
    content: str

class ChatRequest(BaseModel):
    mesaj: str = Field(min_length=1)
    istoric: list[ChatMessage] = []


class ToolCall(BaseModel):
    tool: str
    rezultat: str

class ChatResponse(BaseModel):
    raspuns: str
    apeluri: list[ToolCall]
