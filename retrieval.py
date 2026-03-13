import numpy as np
from embedding import index, documents, embed_text

def retrieve(query, k=3):
    '''
    Finding the most relevant pieces of text(chunks) from your vector
    database when a user asks a question
    '''
    #converts user's question into 1536-dimension embedding vector
    query_embedding = embed_text(query)
    #converts to NumPy format 
    query_vector = np.array([query_embedding]).astype("float32")

    #search the vector database
    distance, indices = index.search(query_vector, k)

    #Retrieve the original text
    result = [documents[i] for i in indices[0]]

    return result