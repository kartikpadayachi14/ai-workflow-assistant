from transformers import pipeline

summarizer = pipeline(
    "text2text-generation",
    model="google/flan-t5-small"
)

def summarize_text(text):

    prompt = f"Summarize this text:\n{text}"

    result = summarizer(
        prompt,
        max_new_tokens=100
    )

    return result[0]['generated_text']
