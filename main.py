from fastapi import FastAPI
from retrieval import retrieve
from embedding import add_documents
from chunking import chunk_text
from dotenv import load_dotenv
from openai import OpenAI
from pypdf import PdfReader
import os

load_dotenv(".env")

#Create the API server
app = FastAPI()
client = OpenAI()

def load_data():
    '''
    -Reads documents
    -Extracts text
    -Splits them into chunks
    -Converts chunks into embeddings
    -Stores them in FAISS
    '''

    texts = []

    reader = PdfReader("data/ManeeResumeSp26.pdf")

    for page in reader.pages:
        texts.append(page.extract_text())

    with open("data/Discord_Arcade_README.md") as f:
        texts.append(f.read())
    
    with open("data/GameEngine_README.md") as f:
        texts.append(f.read())

    with open("data/DelegateU_README.txt") as f:
        texts.append(f.read())

    with open("data/ResumeGPT_README.md") as f:
        texts.append(f.read())

    with open("data/SlimbClimb_Physics_System_README.md") as f:
        texts.append(f.read())

    all_chunks = []

    for t in texts:
        all_chunks.extend(chunk_text(t))

    add_documents(all_chunks)

load_data()


@app.get("/ask") #API Endpoint
def ask(question: str):
    
    #Retrieving Relevant Chunks
    context = retrieve(question)

    #Construct the prompt
    prompt = f""" 
Answer the question using the context below.

Context:
{context}

Question:
{question}
"""
    #Calling the LLM
    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[{"role":"user", "content":prompt}]
    )

    #Extracting the Answer
    answer = response.choices[0].message.content

    #Debug Logging to terminal
    print("\n===== NEW REQUEST =====")
    print("Question:", question)
    print("Answer:", answer)
    print("=======================\n")

    #Return the API Response
    return {
        "answer": response.choices[0].message.content,
        "context": context
    }
