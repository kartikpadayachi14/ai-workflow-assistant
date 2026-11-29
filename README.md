AI Workflow Assistant

An AI-powered workflow automation assistant built using FastAPI, Retrieval-Augmented Generation (RAG), Sentence Transformers, FAISS, Hugging Face Transformers, and Docker.
This project demonstrates modern AI engineering concepts including:

Semantic Search
Vector Databases
Retrieval-Augmented Generation (RAG)
PDF Processing
AI Summarization
AI Email Generation
Docker Deployment
FastAPI Backend APIs
Features

* Document Upload
Upload PDF documents through FastAPI endpoints.

1,Semantic Search
Search documents using embedding similarity instead of keyword matching.

2,AI Summarization
Generate summaries from uploaded documents using transformer models.

3,AI Email Generation
Generate professional emails using Hugging Face models.

4,Retrieval Evaluation
Simple keyword check: does a retrieved chunk contain the expected term?

5,Docker Support
Run the complete application inside Docker containers.

* Installation Steps
pip install -r requirements.txt
*. How to Run

uvicorn app.api:app --reload

*. Docker Commands
docker build -t ai-workflow-assistant .
docker run -p 8000:8000 ai-workflow-assistant

Known limitations

- Summarization and email generation use small FLAN-T5 models, so output quality is basic.
- Retrieval evaluation (evaluation.py) is a keyword check on a handful of queries, not a full benchmark.

Example Workflow
-Upload a PDF
-Store document embeddings in FAISS
-Search semantically
-Retrieve relevant context
-Generate AI-powered responses

