def evaluate_retrieval(retrieved_docs, expected_keyword):

    for doc in retrieved_docs:

        if expected_keyword.lower() in doc.lower():

            return True
        
    return False