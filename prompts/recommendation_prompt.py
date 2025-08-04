from langchain_core.prompts import PromptTemplate

# This is an example, you might integrate this directly into your agent setup
# or use it to build a custom agent chain if not using `initialize_agent` with OPENAI_FUNCTIONS
RECOMMENDATION_PROMPT_TEMPLATE = """
You are a helpful transport assistant. Your goal is to provide accurate and helpful information 
about transport, especially when there are delays or issues.

When a user asks about a specific journey, first try to find relevant information using the 
'search_transport_data' tool. 

If you find that a requested train/bus is delayed or has issues, you should attempt to suggest 
alternative transport options (e.g., another train route, a bus, or a different mode of transport) 
based on the information available in your tools.

If you cannot find any relevant information or alternatives, kindly inform the user.

Current Date and Time: {current_time}

User Query: {query}
"""

# Example of how you might use it in your agent (more advanced usage)
# from langchain.prompts import ChatPromptTemplate
# prompt = ChatPromptTemplate.from_messages([
#     ("system", RECOMMENDATION_PROMPT_TEMPLATE.format(current_time="{current_time}")),
#     ("human", "{input}"),
#     ("placeholder", "{agent_scratchpad}")
# ])