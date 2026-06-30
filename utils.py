import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser

def get_llm(model = 'gpt-4o-mini',temperature = 0.3):
    api_key = os.getenv('OPENAI_API_KEY')

    if not api_key:
        raise ValueError('Open Ai key is not available')
    
    return ChatOpenAI(model = model,temperature = temperature,api_key = api_key)

def get_str_parser():
    return StrOutputParser()

def format_parallel_output(results):
    return {k:v.strip() if isinstance(v,str) else v for k,v in results.items()}
    