# imports
import os
import requests
import json
from typing import List
from dotenv import load_dotenv
from bs4 import BeautifulSoup
from IPython.display import Markdown, display, update_display
from openai import OpenAI

# constants

OLLAMA_API = "http://localhost:11434/api/chat"
HEADERS = {"Content-Type": "application/json"}
MODEL_LLAMA = 'llama3.2'
ollama_via_openai = OpenAI(base_url='http://localhost:11434/v1', api_key='ollama')

# here is the question; type over this to ask something new

question = """
Please explain what this code does and why:
variable = False
"""

def get_code_from_question(question):
    code = question.split('why:')[1]
    return code

system_prompt = "You are an coding assistant that analyzes the code contained within a question that is provided to you \
and provides a concise and thorough explanation of the code, indicating what it does and how it works, and you do not assume that the question is being asked by someone who knows how to code, so it has to be explained down to every detail. Respond in markdown.\
Try to be entertaining in your answer, and keep it fun and simple, but also informative and complete."

def get_explanation_user_prompt(question):
    user_prompt = f"You are being asked a question that basically wants an explanation for this code snippet: {get_code_from_question(question)}\n"
    user_prompt += f"Please, build in markdown an explanation for the user on how this code works.\n"
    user_prompt = user_prompt[:5_000] # Truncate if more than 5,000 characters
    return user_prompt

# Get Llama 3.2 to answer
def llama_explanation(question):
    response = ollama_via_openai.chat.completions.create(
        model=MODEL_LLAMA,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": get_explanation_user_prompt(question)}
          ],
    )
    result = response.choices[0].message.content
    display(Markdown(result))

llama_explanation(question)
