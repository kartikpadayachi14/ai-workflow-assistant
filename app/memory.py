conversation_history = []

def save_to_memory(user_task, response):

    conversation_history.append({
        "question" : user_task,
        "answer" : response
    })

def get_memory():

    return conversation_history

def get_recent_context(limit=3):

    recent = conversation_history[-limit:]

    context = ""

    for item in recent:

        context += f"""
        Question: {item['question']}
        """

    return context