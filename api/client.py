import requests as req
import streamlit as st 
from dotenv import load_dotenv
import os 

try:
  load_dotenv()
except Exception as e:
  print(f"Error: An unexpected error occured at loading envs: {e}")

def get_openai_response(input_text: str):
  try:
    print(f"input prompt : {input_text}")
    url = os.getenv('OLLAMA_QUERY_URL')
    print(f"Fetched the env variables: {url}")
    response = req.post(url, json={'input': {'question': input_text}}, timeout=30)
    response.raise_for_status()  # Raises an HTTPError for bad responses
    print(f"Response: {response.json()['output']}")
    return response.json()['output']
  except Exception as e:
    print(f"Error: An unexpected error occurred: {e}")
    return None

st.title('Langchain demo with Ollama apis')
input_text = st.text_input('Write your prompt')
if input_text :
  st.write(get_openai_response(input_text))