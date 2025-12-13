from langchain_core.prompts import ChatPromptTemplate
from langchain_community.llms.ollama import Ollama
from langchain_core.output_parsers import StrOutputParser
import streamlit as st
from dotenv import load_dotenv

try:
  load_dotenv()
except:
  raise "Failed to load env variables ... Sad"

if "messages" not in st.session_state:
    st.session_state.messages = []

st.title("Your personal chattie")

if st.button("Clear Conversation"):
    st.session_state.messages = []
    st.rerun()

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

text_input = st.chat_input("Ask anything")

def create_prompt_with_history(user_input, history):
    messages = [("system", "answer all the queries")]
    
    for msg in history:
        if msg["role"] == "user":
            messages.append(("user", msg["content"]))
        elif msg["role"] == "assistant":
            messages.append(("assistant", msg["content"]))
    
    messages.append(("user", user_input))
    
    return ChatPromptTemplate.from_messages(messages)

llm = Ollama(model="gemma3:1b") 
output_parser = StrOutputParser()

if text_input:
    st.session_state.messages.append({"role": "user", "content": text_input})
    
    with st.chat_message("user"):
        st.write(text_input)
    
    prompt = create_prompt_with_history(text_input, st.session_state.messages[:-1])
    chain = prompt | llm | output_parser
    
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response = chain.invoke({})
            st.write(response)
    
    st.session_state.messages.append({"role": "assistant", "content": response})

