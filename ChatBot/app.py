from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_community.llms import Ollama
import streamlit as st
import os
from dotenv import load_dotenv

load_dotenv()
os.environ["LANGCHAIN_TRACING_V2"] = "True"
os.environ["LANGCHAIN_API_KEY"] = os.getenv("LANGCHAIN_API_KEY")

# Prompt Template

prompt = ChatPromptTemplate.from_messages(
    [
        ("system","You are helpful assistant. Please response to the user queries"),
        ("user","Question : {question}")
    ]
)

# Streamlit Framework

st.title("LangChain Demo with Deepseek-r1")
input_text = st.text_input("Search whatever you want to!")

# Deepseek-r1 LLM

llm = Ollama(model="deepseek-r1")
output_parser = StrOutputParser()
chain = prompt|llm|output_parser

if input_text :
    st.write(chain.invoke({"question":input_text}))