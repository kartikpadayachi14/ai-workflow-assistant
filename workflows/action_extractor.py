
import re

def extract_actions(text):

    
    items = re.split(r'\.\s+', text)

    
    cleaned_items = []

    for item in items:

        item = item.strip()
        if len(item) < 15:
            continue

        if "discussed" in item.lower():
            continue

        if "meeting notes" in item.lower():
            continue

        if item:
            cleaned_items.append(item)

    
    formatted_output = [f"{item}" for item in cleaned_items]
    

    return formatted_output