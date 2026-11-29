from transformers import pipeline

generator = pipeline(
    "text2text-generation",
    model="google/flan-t5-small"
)

def generate_email(topic):

    prompt = f"Write a professional email about: {topic}"

    result = generator(
        prompt,
        max_new_tokens=120
    )

    return result[0]['generated_text']