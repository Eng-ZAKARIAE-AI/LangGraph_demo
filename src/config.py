import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings

load_dotenv()

# -----------------------------
# MODELS
# -----------------------------

def get_chat_model(model_name="gemini-3-flash-preview", temperature=0):
    return ChatGoogleGenerativeAI(
        model=model_name,
        temperature=temperature,
        google_api_key=os.environ.get("GEMINI_API_KEY")
    )

basic_model = get_chat_model(model_name="gemini-3-flash-preview")
advanced_model = get_chat_model(model_name="gemini-3-flash-preview")


def get_embeddings_model():
    return GoogleGenerativeAIEmbeddings(
        model="models/embedding-001",
        google_api_key=os.environ.get("GEMINI_API_KEY")
    )