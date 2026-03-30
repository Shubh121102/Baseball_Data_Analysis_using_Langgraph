from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
import os

load_dotenv()

if not os.environ["GOOGLE_API_KEY"]:
    os.environ["GOOGLE_API_KEY"] = os.getenv("GOOGLE_API_KEY")

class LLMClient:  
    llm = ChatGoogleGenerativeAI(model = "gemini-2.5-flash",
    google_api_key = os.environ["GOOGLE_API_KEY"],
    temperature = 0.3)