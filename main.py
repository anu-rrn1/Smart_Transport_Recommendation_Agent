import streamlit as st
from agent.agent import create_transport_agent
from datetime import datetime

st.set_page_config(page_title="Transport Recommendation Assistant", page_icon="🚆")

st.title("🚆 Transport Recommendation Assistant")
st.markdown("Ask me about train statuses and I'll try to suggest alternatives if there are delays!")

# Initialize the agent (cached to avoid re-initializing on every rerun)
@st.cache_resource
def get_agent():
    return create_transport_agent()

agent = get_agent()

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat messages from history on app rerun
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# React to user input
if prompt := st.chat_input("What transport information are you looking for?"):
    # Display user message in chat message container
    st.chat_message("user").markdown(prompt)
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            # You might need to add current_time to the prompt if your agent directly uses a prompt string
            # For OPENAI_FUNCTIONS agent, the tool will handle the context, but you can add it
            # to the user query if helpful.
            
            # If your prompt template uses {current_time}, ensure it's passed here.
            # agent.invoke({"input": prompt, "current_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")})
            
            response = agent.invoke({"input": prompt})
            st.markdown(response["output"])
            st.session_state.messages.append({"role": "assistant", "content": response["output"]})