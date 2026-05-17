def detect_task(user_input):
    user_input = user_input.lower()

    if "summarize" in user_input:
        return "summarization"
    
    elif "email" in user_input:
        return "email_generation"
    
    elif "action" in user_input:
        return "action_extraction"
    
    else:
        return "general"