from fastapi import Depends, FastAPI, HTTPException
from langsmith.evaluation.evaluator import Category

import s50_model
import s50_rag
from s50_model import get_db, init_db
from s50_schema import Category, GuideCreate, ChatRequest, ChatResponse
from s50_agent import ruleaza_agent

init_db()
with s50_model.SessionLocal() as s:
    s50_rag.indexeaza_toate(s50_model.toate_ghidurile(s))

app = FastAPI(title="IT Career Mentor", version="1.0.0 (s50, RAG)")


def guide_dict(g):
    return {
        "id": g.id,
        "titlu": g.titlu,
        "categorie": g.categorie,
        "continut": g.continut,
        "data": g.data.isoformat(),
    }


@app.get("/guides", summary="List guides", tags=["Guides"])
def list_guides(category: Category | None = None, db=Depends(get_db)):
    category_text = category.value if category is not None else None
    return [
        guide_dict(g)
        for g in s50_model.toate_ghidurile(db, category_text)
    ]

@app.post("/guides", status_code=201, summary="Add a guide", tags=["Guides"])
def create_guide(data: GuideCreate, db=Depends(get_db)):
    g = s50_model.gaseste_ghid_dupa_titlu(db, data.titlu)
    if g is not None:
        raise HTTPException(status_code=400, detail=f"The guide '{data.titlu}' already exists")
    g = s50_model.adauga_ghid(db, data.titlu, data.categorie.value, data.continut)
    s50_rag.indexeaza_ghid(g)
    return guide_dict(g)


@app.delete("/guides/{guide_id}", summary="Delete a guide", tags=["Guides"])
def delete_guide(guide_id: int, db=Depends(get_db)):
    g = s50_model.sterge_ghid(db, guide_id)
    if not g:
        raise HTTPException(status_code=404, detail=f"Guide {guide_id} does not exist")
    s50_rag.sterge_din_index(guide_id)
    return {"deleted": guide_id}


@app.get("/search", summary="Search guides", tags=["Search"])
def search(question: str, n: int = 2):
    if n < 1 or n > 5:
        raise HTTPException(status_code=400, detail=f"n must be between 1 and 5 (received {n})")
    return s50_rag.cauta(question, n)


@app.post(
    "/chat",
    response_model=ChatResponse,
    summary="Chat with the AI mentor",
    tags=["Chat"],
)
def chat(data: ChatRequest):
    history = []
    for m in data.istoric:
        history.append(m.model_dump())

    try:
        answer, calls = ruleaza_agent(data.mesaj, history)
    except Exception as e:
        raise HTTPException(
            status_code=502,
            detail=f"AI model error: {e}",
        )

    return ChatResponse(raspuns=answer, apeluri=calls)


import uvicorn
uvicorn.run(app, host="127.0.0.1", port=8005)
