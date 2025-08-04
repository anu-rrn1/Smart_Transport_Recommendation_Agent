import os
import pinecone
from dotenv import load_dotenv

load_dotenv()

# Load API key and environment
pinecone_api_key = os.getenv("PINECONE_API_KEY")
pinecone_env = os.getenv("PINECONE_ENVIRONMENT")

# Initialize Pinecone
pinecone.init(api_key=pinecone_api_key, environment=pinecone_env)

# Create index (only once)
index_name = "transport-assistant"
if index_name not in pinecone.list_indexes():
    pinecone.create_index(index_name, dimension=1536, metric="cosine")  # 1536 for OpenAI

# Connect to index
index = pinecone.Index(index_name)

from langchain.embeddings import OpenAIEmbeddings
from langchain.vectorstores import Pinecone

def store_texts_in_vector_db(text_list, metadatas=None):
    embeddings = OpenAIEmbeddings()
    vectorstore = Pinecone(index, embeddings.embed_query, "text")
    vectorstore.add_texts(texts=text_list, metadatas=metadatas or [{}])
