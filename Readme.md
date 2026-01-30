## CHATBOT RAG FROM A WEBSITE

This project implements a Retrieval Augmented Generation (RAG) backend using
Playwright for crawling, Chroma for vector storage, and LangChain + OpenAI for
question answering.
Note : The application is completely focused on the RAG implemention not on fully API focused . ui


![rag](./image/RAG.jpg)

## Architecture
```
Swagger docs
   |
FastAPI
 ├── /ingest
 └── /query
        |
     Chroma DB
        |
      OpenAI


```
## Tech stack

- Python
- FastAPI
- Playwright
- LangChain
- ChromaDB
- OpenAI
## Folder structure
```
project/
├── api.py
├── rag  
     ├── utils.py

          ├── crawler.py

     ├── ingest.py
     ├── query.py

├── chroma_langchain_db/
├── .env
├── api.py
```
### ✅ Run server

Install:
```bash 
  pip install -r requirements.txt
  playwright install

```
ENV
```
Create .env:

OPENAI_API_KEY=your_key

```
Start:
```bash
uvicorn api:app --reload
```
## API Endpoints


Ingest
POST /ingest
Body:
```
    {
      "url": "https://example.com"
    }
```
Query
POST /query
```
Body:
    {
      "query": "What products?"
    }
```

## TEST :
```
  http://127.0.0.1:8000/docs
```
## NOTE:

- Run / ingest once per site.
- Chroma persists vectors on disk.
- / query does not re-scrape.


## Feature Improvements:
- Multi-page crawling
- Auth
- Redis chat memory
- Docker support