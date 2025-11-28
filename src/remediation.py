#import openai
#import requests

from src.ollama_client import ollama_query

def suggest_remediation(log: str) -> str:
    prompt = f"""
    Given this log:

    {log}
    Suggest an actionable remediation step.
    """

    return ollama_query(prompt, model_selected="mistral")

#response = openai.ChatCompletion.create(
        #model="gpt-4",
        #messages=[{"role": "user", "content": prompt}],
        #max_tokens=150
 #)
    #return response['choices'][0]['message']['content'].strip()

