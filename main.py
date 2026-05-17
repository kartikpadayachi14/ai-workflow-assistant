from router  import detect_task 
from workflows.summarizer import summarize_text
from workflows.email_generator import generate_email
from workflows.action_extractor import extract_actions

user_input = input("Enter your request:\n")

task = detect_task(user_input)

if task == "summarization":

    text = input("Enter text:/n")

    result = summarize_text(text)

    print("\n ==== SUMMARY =====")
    print(summary)

elif task == "email_generation":

    text = input("What should the email be about?\n")
    
    result = generate_email(text)

    print("\n ==== EMAIL ====")
    print(result)

elif task == "action_extraction":

    text = input("Enter meeting notes/text:\n")

    result = extract_actions(text)

    print("\n ==== ACTION ITEMS ====")
    print(result)

else: 
    print("Task not supported.")
    