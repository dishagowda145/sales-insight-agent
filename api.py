from fastapi import FastAPI
from pydantic import BaseModel
from agent import ask

app = FastAPI(title="Sales Insight Agent")

class Query(BaseModel):
    question: str
    session: str = "default"

@app.post("/ask")
def ask_endpoint(q: Query):
    return {"answer": ask(q.question, q.session)}
