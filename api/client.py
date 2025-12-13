import requests as req
import streamlit as st 

def get_openai_response(input_text: str):
  try:
    url = 'http://localhost:8000/ollama/query'
    response = req.post(url, json={'input': {'topic': input_text}}, timeout=30)
    response.raise_for_status()  # Raises an HTTPError for bad responses
    print(response)
    return response.json()['output']
  except Exception as e:
    print(f"Error: An unexpected error occurred: {e}")
    return None