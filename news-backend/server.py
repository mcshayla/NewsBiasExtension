from fastapi import FastAPI
from pydantic import BaseModel

import requests


app = FastAPI()

OLLAMA_URL = "http://localhost:11434/api/generate"



class Article(BaseModel):
    text: str



@app.post("/models")
def ask_models(article: Article):

    classify_prompt = f"""
        Classify the political bias of the article provided as 'Left', 'Center', or 'Right'.
        Respond with only one word.
        Article:
        {article.text}
        """
    
    #  "model": "mistral",
    classify_response = requests.post(OLLAMA_URL, json={
        "model": "mistral",
        "prompt": classify_prompt,
        "stream": False
    })

    classified_bias = classify_response.json().get("response", "").strip()

    summarize_prompt = f"""
        Provide a brief 2-3 bullet point summary of the following news article. Each bullet point should only be one sentence.
        Article:
        {article.text}
    """

    summarized_response = requests.post(OLLAMA_URL, json={
        "model": "mistral",
        "prompt": summarize_prompt,
        "stream": False
    })

    bullet_points = summarized_response.json().get("response", "").strip()

    return {
        "bias": classified_bias,
        "bullet_points": bullet_points
    }