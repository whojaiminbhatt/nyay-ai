from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Nyay AI")

# Allow all origins for now (SaaS Core will talk to this)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def health_check():
    return {"status": "healthy", "service": "Nyay AI Engine"}

@app.post("/ingest")
def ingest_document(file_url: str):
    # TODO: Implement PDF download and embedding logic
    return {"message": f"Ingesting file from {file_url}"}

@app.post("/chat")
def chat(query: str):
    # TODO: Implement RAG retrieval and generation
    return {"answer": f"Echo: {query}"}
