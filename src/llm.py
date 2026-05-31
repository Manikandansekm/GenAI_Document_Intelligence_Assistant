
import os 
from dotenv import load_dotenv
from langchain_groq import ChatGroq

#Load environment variables from .env file
load_dotenv()

#initialize the Groq LLM with the API key from environment variables
groq_api_key = os.getenv("GROQ_API_KEY")
llm =ChatGroq(
    api_key = groq_api_key,
    model_name ="llama-3.1-8b-instant"
)

#Test the LLM with a simple prompt
response = llm.invoke('What is the context window of this model?')
print(response.content)