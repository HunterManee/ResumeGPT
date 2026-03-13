from dotenv import load_dotenv
import faiss
import numpy as np
from openai import OpenAI


load_dotenv()
#initializes the OpenAI API client so code can request text embedding
client = OpenAI()

#Creating the Vector Index
dimension = 1536  #Embedding size
index = faiss.IndexFlatL2(dimension)
#Each vector the semantic meaning of a text chunk

#Store Orginal Documents
documents = []

def embed_text(text):
    '''
    Sends text to OpenAI
    OpenAI converts it into a 1536-dimension vector
    Returns that vector
    '''
    response = client.embeddings.create(
        model="text-embedding-3-small",
        input=text
    )

    return response.data[0].embedding


def add_documents(chunks):
    '''
    Adds chunks of text to the vector database
    '''
    global documents

    vectors = []

    for chunk in chunks:
        emb = embed_text(chunk) #create an embedding
        vectors.append(emb) #Save the vector
        documents.append(chunk) #Save the original text

    vectors = np.array(vectors).astype("float32") #convert vectors to NumPy format
    index.add(vectors) #Add vectors to the FAISS index

    return index