from fastapi import FastAPI
from pydantic import BaseModel
from router import detect_task
from app.memory import save_to_memory, get_memory
from fastapi import UploadFile, File
from app.rag_pipeline import generate_answer
import shutil

from app.document_processor  import extract_text_from_pdf,split_text
from app.vector_store import VectorStore
from workflows.summarizer import summarize_text
from workflows.email_generator import generate_email
from workflows.action_extractor import extract_actions

app = FastAPI()
vector_store = VectorStore()

class UserRequest(BaseModel):
    task: str
    text: str


@app.post("/process")
def process_request(request: UserRequest):

    task = detect_task(request.task)

    if task == "summarization":
        result = summarize_text(request.text)

    elif task == "email_generation":
        result = generate_email(request.text)

    elif task == "action_extraction":
        result = extract_actions(request.text)

    else:
        result = "Task not supported."

    save_to_memory(request.task, result)

    return {
        "task" : task,
        "result": result
    }

@app.get("/memory")
def memory():

    return{
        "history": get_memory()
    }

@app.post("/meeting_workflow")
def meeting_workflow(request: UserRequest):

    summary = summarize_text(request.text)

    actions = extract_actions(request.text)

    save_to_memory("meeting_summary", summary)
    save_to_memory("action_extraction", actions)

    return {
        "summary": summary,
        "action_items" : actions
    }

@app.post("/Upload_document")
async def upload_document(file: UploadFile = File(...)):

    file_location = f"temp_{file.filename}"

    with open(file_location, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    text = extract_text_from_pdf(file_location)

    chunks = split_text(text)

    print("TOTAL CHUNKS:", len(chunks))
    print(chunks[0])

    vector_store.add_documents(chunks)

    return{
        "message": "Document uploaded successfully"
        }

@app.get("/search")
def search_documents(query: str):

    results = vector_store.hybrid_search(query)

    return {
        "query" : query ,
        "results" : results
    }

@app.get("/ask")
def ask_question(query: str):

    retrieved_docs = vector_store.hybrid_search(query)

    answer = generate_answer(query, retrieved_docs)

    return {
        "question": query,
        "retrieved_context": retrieved_docs,
        "answer": answer
    }