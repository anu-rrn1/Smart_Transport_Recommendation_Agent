from langchain.agents import initialize_agent, AgentType
from langchain_openai import ChatOpenAI
from agent.tools import search_transport_data # Import your custom tool
import os
from dotenv import load_dotenv
import logging

load_dotenv()

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def create_transport_agent():
    """
    Initializes and returns a LangChain agent capable of providing transport recommendations.
    """
    llm = ChatOpenAI(
        temperature=0.7, # Adjust creativity vs. determinism
        model_name="gpt-4o", # Or "gpt-3.5-turbo", ensure you have access and set OPENAI_API_KEY
        openai_api_key=os.getenv("OPENAI_API_KEY")
    )

    tools = [
        search_transport_data,
        # Add other tools here if you create them, e.g., get_current_time
    ]

    # The agent type determines how the LLM decides which tool to use.
    # REACT is a common and effective choice.
    agent = initialize_agent(
        tools,
        llm,
        agent=AgentType.OPENAI_FUNCTIONS, # Using OpenAI's function calling for better tool usage
        verbose=True, # Set to True for debugging to see agent's thought process
        handle_parsing_errors=True # Important for robust agents
    )

    # You can also customize the prompt further if needed, though OpenAI_FUNCTIONS
    # handles a good default. For more complex control, consider `create_react_agent`
    # and a custom prompt template.

    logging.info("LangChain transport agent initialized.")
    return agent