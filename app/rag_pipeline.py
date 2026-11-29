from transformers import pipeline
from app.memory import get_recent_context

generator = pipeline("text2text-generation", model = "google/flan-t5-base")

def generate_answer(question, retrieved_docs):

    context = "\n". join(retrieved_docs)

    memory_context = get_recent_context()

    prompt = f"""
    You are an AI enterprise assistant.

    Previous Conversation:
    {memory_context}

    Document Context:
    {context}

    Answer the user's question using ONLY the provided context.

    Question:
    {question}

    If the answer is not in the context,
    say "I don't know."

    Answer:
    """

    result = generator(prompt, max_length = 200)

    return result[0]["generated_text"]