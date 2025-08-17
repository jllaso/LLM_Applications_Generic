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

MODEL_GPT = 'gpt-4o-mini'

# set up environment
load_dotenv(override=True)
api_key = os.getenv('OPENAI_API_KEY')


if api_key and api_key.startswith('sk-proj-') and len(api_key)>10:
    print("API key looks good so far")
else:
    print("There might be a problem with your API key? Please visit the troubleshooting notebook!")
    
openai = OpenAI()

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

# Get gpt-4o-mini to answer, with streaming
def gpt_stream_explanation(question):
    stream = openai.chat.completions.create(
        model=MODEL_GPT,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": get_explanation_user_prompt(question)}
          ],
        stream=True
    )
    
    response = ""
    display_handle = display(Markdown(""), display_id=True)
    for chunk in stream:
        response += chunk.choices[0].delta.content or ''
        response = response.replace("```","").replace("markdown", "")
        update_display(Markdown(response), display_id=display_handle.display_id)


gpt_stream_explanation(question)
