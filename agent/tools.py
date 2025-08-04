from langchain.tools import tool
from langchain.embeddings import OpenAIEmbeddings
from langchain.vectorstores import Pinecone
import pinecone
import os
import yaml
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

# Load config for Pinecone index name
with open("config/config.yaml", "r") as f:
    config = yaml.safe_load(f)

pinecone_index_name = config["pinecone"]["index_name"]

@tool
def search_transport_data(query: str, k: int = 5) -> str:
    """
    Searches the Pinecone vector database for relevant transport information based on a query.
    Useful for answering questions about train delays, alternative routes, etc.
    The query should be a clear description of the transport information needed.
    Returns a string summarizing the top K relevant transport records found.
    """
    try:
        embeddings = OpenAIEmbeddings()
        # Connect to the existing Pinecone index
        pinecone_api_key = os.getenv("PINECONE_API_KEY")
        pinecone_env = os.getenv("PINECONE_ENVIRONMENT")
        pinecone.init(api_key=pinecone_api_key, environment=pinecone_env)
        index = pinecone.Index(pinecone_index_name)
        
        vectorstore = Pinecone(index, embeddings.embed_query, "text")

        # Perform a similarity search
        docs = vectorstore.similarity_search(query, k=k)

        if not docs:
            return "No relevant transport information found for your query."

        results = []
        for doc in docs:
            # You might want to format this based on what's most useful for the LLM
            # For example, prioritize status and alternative suggestions if available in metadata
            content = doc.page_content
            metadata = doc.metadata
            
            result_str = f"Transport Info: {content}"
            if metadata:
                result_str += f" (Details: {', '.join([f'{k}: {v}' for k, v in metadata.items()])})"
            results.append(result_str)
            
        logging.info(f"Found {len(results)} relevant documents for query: '{query}'")
        return "\n".join(results)

    except Exception as e:
        logging.error(f"Error searching Pinecone: {e}")
        return f"An error occurred while searching for transport data: {e}"

# You might add more tools here, for example:
# @tool
# def get_current_time() -> str:
#     """Returns the current date and time."""
#     from datetime import datetime
#     return str(datetime.now())