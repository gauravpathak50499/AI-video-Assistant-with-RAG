import shutil, tempfile, uuid
from pathlib import Path

from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from fastapi.responses import FileResponse
from pydantic import BaseModel

from main import run_pipeline, ask_question  # rename if your pipeline file differs

app = FastAPI(title="ClipScribe")
chains = {}  # in memory: cleared when the server restarts


@app.get("/")
def home():
    return FileResponse(Path(__file__).parent / "index.html")


@app.post("/api/process")
def process(language: str = Form("english"), url: str = Form(""), file: UploadFile = File(None)):
    with tempfile.TemporaryDirectory() as tmp:
        if file:
            path = Path(tmp) / Path(file.filename).name
            with path.open("wb") as out:
                shutil.copyfileobj(file.file, out)
            source = str(path)
        elif url.startswith(("https://", "http://")):
            source = url
        else:
            raise HTTPException(400, "Enter a full video link or upload a file.")
        result = run_pipeline(source, language)
    job = str(uuid.uuid4())
    chains[job] = result.pop("rag_chain")
    return {"id": job, **result}


class Question(BaseModel):
    id: str
    question: str


@app.post("/api/ask")
def ask(q: Question):
    if q.id not in chains:
        raise HTTPException(404, "Session expired. Analyse the video again.")
    return {"answer": ask_question(chains[q.id], q.question)}
