# ==========================================
# Import Libraries
# ==========================================

from fastapi import FastAPI
from pydantic import BaseModel
from dotenv import load_dotenv

import google.generativeai as genai
import os


# ==========================================
# Load Environment Variables
# ==========================================

load_dotenv()


# ==========================================
# Configure Gemini
# ==========================================

genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

model = genai.GenerativeModel(
    "gemini-2.5-flash"
)


# ==========================================
# Create FastAPI App
# ==========================================

app = FastAPI()


# ==========================================
# Request Body Schema
# ==========================================

class MedicalRequest(BaseModel):

    # Symptoms entered by user

    symptoms: str


# ==========================================
# Home Endpoint
# ==========================================

@app.get("/")

def home():

    return {
        "message": "AI Medical Assistant Running"
    }


# ==========================================
# Medical Assistant Endpoint
# ==========================================

@app.post("/medical-assistant")

def medical_assistant(request: MedicalRequest):

    # Symptoms entered by user

    symptoms = request.symptoms


    # Prompt Engineering

    prompt = f"""
    You are an AI Medical Assistant.

    Symptoms:
    {symptoms}

    Provide:

    1. Possible causes
    2. Home remedies
    3. When to consult a doctor
    4. Emergency warning signs

    Add disclaimer:
    This is not a medical diagnosis.
    """


    # Gemini Response

    response = model.generate_content(prompt)


    return {
        "response": response.text
    }