import os

os.environ["KMP_DUPLICATE_LIB_OK"] = "TRUE"

from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import faiss 
import numpy as np

from rank_bm25 import BM25Okapi 

model = SentenceTransformer('all-MiniLM-L6-v2')

class VectorStore:

    def __init__(self):
        
        self.documents = []

        self.tokenized_docs = []

        self.index = faiss.IndexFlatL2(384)

    def add_documents(self,texts):

        embeddings = model.encode(texts)

        self.index.add(np.array(embeddings).astype('float32'))

        self.documents.extend(texts)

        for text in texts:

            tokens = text.lower().split()

            self.tokenized_docs.append(tokens)

            self.bm25 = BM25Okapi(self.tokenized_docs)

    def semantic_search(self, query, k = 3):

        query_embedding = model.encode([query])

        distances, indices = self.index.search(np.array(query_embedding).astype('float32'),k)

        results = []

        for idx in indices[0]:
            results.append(self.documents[idx])
            
        return results
    
    def keyword_search(self, query, k=3):

        tokenized_query = query.lower().split()

        scores = self.bm25.get_scores(tokenized_query)

        top_indices = np.argsort(scores)[::-1][:k]

        results = []

        for idx in top_indices:

            results.append(self.documents[idx])

        return results
    
    def hybrid_search(self, query, k=3):

        semantic_results = self.semantic_search(query, k)

        keyword_results = self.keyword_search(query, k)

        combined = semantic_results + keyword_results 

        unique_results = list(dict.fromkeys(combined))

        return unique_results[:k]