from fastapi import FastAPI, Query
from langchain_core.prompts import ChatPromptTemplate
from langchain_community.llms.ollama import Ollama
from langserve import add_routes

import uvicorn
import os 
from dotenv import load_dotenv

try:
  load_dotenv()
except:
  raise Exception()

app = FastAPI(
  title="Langchain server",
  version="1.0.0",
  description="a simple learning activity"
)

prompt = ChatPromptTemplate.from_template("Answer the following question: {question}")
model = Ollama(model="gemma3:1b")
chain = prompt | model

add_routes(
  app,
  chain,
  path="/ollama"
)

@app.get("/ollama/query")
async def ollama_with_query(
  question: str = Query(..., description="The question to ask"),
  model_name: str = Query(None, description="Optional model name override")
):
  if model_name:
    model_override = Ollama(model=model_name)
    chain_override = prompt | model_override
    result = chain_override.invoke({"question": question})
  else:
    result = chain.invoke({"question": question})
  return {"response": result}

if __name__ == "__main__":
  uvicorn.run(app, host="0.0.0.0", port=8000)
 