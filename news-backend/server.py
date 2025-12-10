from fastapi import FastAPI
from pydantic import BaseModel
import json

import requests


app = FastAPI()

OLLAMA_URL = "http://localhost:11434/api/generate"



class Article(BaseModel):
    text: str



@app.post("/models")
def ask_models(article: Article):

    classify_prompt = f"""
        Return JSON.

        Bias: Left, Center, or Right.
        Summary: 2-3 bullets.

        {article.text}
        """

    # classify_prompt = f"""
    #     Classify the political tone and bias with exactly ONE of these words: "Left", "Center", "Right".
    #     Summarize the article in 2-3 simple and brief bullet points.
    #     Return like bias: bias, summary: summary.
    #     Article: {article.text}
    # """

    # classify_prompt = f"""
    #     Classify the political bias of the following article. Choose exactly ONE of these words: Left, Center, Right.
    #     Focus on **the perspective, tone, and framing** of the article, not just keywords like names or policies.
    #     Put the bias word **only on the first line**, nothing else.
    #     Then, on the following lines, provide exactly 3 one-sentence very brief bullet points summarizing the article, each starting with a dash on a new line.
    #     Article:
    #     {article.text}
    #     """
    
    #  "model": "mistral",
    model_response = requests.post(OLLAMA_URL, json={
        "model": "mistral",
        "prompt": classify_prompt,
        "stream": False
    })



    response = model_response.json().get("response", "")
    print(response)
    # lines = response.splitlines()
    # bias = lines[0].strip() if lines else ""
    # bullet_points = [line.strip() for line in lines[1:] if line.strip()]

    # Return as dictionary


    parsed = json.loads(response)


    result = {
        "bias": parsed.get("Bias", "Unknown"),
        "bullet_points": parsed.get("Summary", [])
    }

    return result

    # classify_prompt = f"""
    #     Classify the political bias of the article provided as 'Left', 'Center', or 'Right'.
    #     Respond with only one word.
    #     Article:
    #     {article.text}
    #     """
    
    # #  "model": "mistral",
    # classify_response = requests.post(OLLAMA_URL, json={
    #     "model": "mistral",
    #     "prompt": classify_prompt,
    #     "stream": False
    # })

    # classified_bias = classify_response.json().get("response", "").strip()

    # summarize_prompt = f"""
    #     Provide a brief 2-3 bullet point summary of the following news article. Each bullet point should only be one sentence.
    #     Article:
    #     {article.text}
    # """

    # summarized_response = requests.post(OLLAMA_URL, json={
    #     "model": "mistral",
    #     "prompt": summarize_prompt,
    #     "stream": False
    # })

    # bullet_points = summarized_response.json().get("response", "").strip()

    # return {
    #     "bias": classified_bias,
    #     "bullet_points": bullet_points
    # }