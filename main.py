from langchain import hub
from langchain.document_loaders import TextLoader
from langchain_core.vectorstores import InMemoryVectorStore
from langchain_ollama import ChatOllama, OllamaEmbeddings
from langchain_text_splitters import CharacterTextSplitter
from flask import Flask, request
from flask_cors import CORS
import os

def create_store(db_file_path, embeddings):
    file_path = "./cat-facts.txt"
    loader = TextLoader(file_path, encoding="utf8") # without 'encoding' may crash
    docs = loader.load()
    text_splitter = CharacterTextSplitter(
        separator="\n",
        chunk_size=100,
        chunk_overlap=0,
        length_function=len,
    )
    all_splits = text_splitter.split_documents(docs)
    vector_store = InMemoryVectorStore(embeddings)
    vector_store.add_documents(documents=all_splits)
    vector_store.dump(db_file_path)
    
def load_or_create_storer(db_file_path, embeddings):
    db_file_exists = (os.path.exists(db_file_path) and os.path.isfile(db_file_path))

    if (not db_file_exists):
        create_store(db_file_path, embeddings)


# Create/Load store and start LLM
db_file_path = "./.vectors"
embeddings = OllamaEmbeddings(model="llama3.2:1b")  
llm = ChatOllama(model="llama3.2:1b")
load_or_create_storer(db_file_path, embeddings)

# Create Flask app 
app = Flask(__name__)
CORS(app)
@app.route("/", methods=["POST"])
def ask():
    query = request.json["prompt"]
    vector_store = InMemoryVectorStore.load(db_file_path, embeddings)
    retrieved_docs = vector_store.similarity_search(query)
    docs_content = "\n\n".join(doc.page_content for doc in retrieved_docs)
    prompt = hub.pull("rlm/rag-prompt")
    prompt = prompt.invoke({"question": query, "context": docs_content})
    answer = llm.invoke(prompt)
    
    print()
    print(query)
    print()
    print(answer.content)
    print("-"*60)
    return {
        "question": query,
        "ans": answer.content
    }
    
@app.route("/test")
def test():
    return "Test"