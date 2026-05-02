import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

deepseekv32_model = ChatOpenAI(
    model="deepseek/deepseek-v3.2",
    openai_api_key=os.getenv("OPENROUTER_API_KEY"),
    openai_api_base="https://openrouter.ai/api/v1",
    default_headers={
        "HTTP-Referer": "http://localhost",
        "X-Title": "my-langchain-app"
    },
    max_completion_tokens=500,
    temperature=0.5,
)

gpt41_pro_model = ChatOpenAI(
    model='openai/gpt-4.1',
    api_key=os.getenv('OPENROUTER_API_KEY'),
    base_url='https://openrouter.ai/api/v1',
    
    default_headers={
        'HTTP-Referer': 'http://localhost',
        'X-Title': 'Sequential-Task-Agent'
    },
    
    temperature=0.5,
    max_completion_tokens=500
)

Gemini25_FlashLite_Model = ChatOpenAI(
    model='google/gemini-2.5-flash-lite',
    api_key=os.getenv('OPENROUTER_API_KEY'),
    base_url='https://openrouter.ai/api/v1',
    
    default_headers={
        'HTTP-Referer': 'http://localhost',
        'X-Title': 'Sequential-Task-Agent'
    },
    temperature=0.5,
    max_completion_tokens=500
)

Gemini25_Flash_Model = ChatOpenAI(
    model='google/gemini-2.5-flash',
    api_key=os.getenv('OPENROUTER_API_KEY'),
    base_url='https://openrouter.ai/api/v1',
    
    default_headers={
        'HTTP-Referer': 'http://localhost',
        'X-Title': 'Sequential-Task-Agent'
    },
    temperature=0.5,
    max_completion_tokens=500
)
