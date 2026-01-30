# api.py

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from rag.ingest import scrape
from rag.query import answer_query, QueryResponse

app = FastAPI()

# ---------- Request Models ----------


class IngestRequest(BaseModel):
    url: str


class QueryRequest(BaseModel):
    query: str


# ---------- INGEST (ONE TIME) ----------


@app.post("/ingest")
def ingest(req: IngestRequest):
    try:
        if not req.url:
            raise HTTPException(status_code=400, detail="URL is required")

        # Crawl site
        scrape(req.url)

        return {
            "success": True,
            "message": "Site scraped and indexed successfully"
        }

    except Exception as e:
        return {"success": False, "error": str(e)}


# ---------- QUERY (MANY TIMES) ----------


@app.post("/query")
def query(req: QueryRequest):
    try:
        result = answer_query(req.query)

        return result["structured_response"]
    except Exception as e:
        return {"success": False, "error": str(e)}
