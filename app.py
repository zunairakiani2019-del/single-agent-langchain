import os
import streamlit as st
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_community.tools.tavily_search import TavilySearchResults
from langchain.agents import create_agent

load_dotenv()

st.set_page_config(page_title="Single Agent AI", page_icon="🤖")
st.title("🤖 Single Agent with LangChain")

llm = ChatGroq(model="llama-3.3-70b-versatile", temperature=0)
search_tool = TavilySearchResults(max_results=3)
tools = [search_tool]

agent = create_agent(
    model=llm,
    tools=tools,
    system_prompt="You are a helpful AI assistant. Use the search tool whenever you need up-to-date information."
)

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if user_query := st.chat_input("Kuch bhi poochein (e.g., Islamabad ka aaj ka weather kya hai?)..."):
    st.session_state.messages.append({"role": "user", "content": user_query})
    with st.chat_message("user"):
        st.markdown(user_query)

    with st.chat_message("assistant"):
        with st.spinner("Agent soch raha hai..."):
            response = agent.invoke({"messages": [("user", user_query)]})
            answer = response["messages"][-1].content
            st.markdown(answer)
            st.session_state.messages.append({"role": "assistant", "content": answer})