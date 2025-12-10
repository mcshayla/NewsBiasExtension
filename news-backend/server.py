from fastapi import FastAPI
from pydantic import BaseModel
from transformers import AutoTokenizer, AutoModelForSequenceClassification
import torch
import requests


# https://replicate.com/blog/run-mistral-7b-with-api?utm_source=chatgpt.com

import requests


app = FastAPI()

OLLAMA_URL = "http://localhost:11434/api/generate"

# MODEL_NAME = "cardiffnlp/xlm-twitter-politics-sentiment"
# MODEL_NAME = 
tokenizer = AutoTokenizer.from_pretrained("bert-base-cased")
classifier = AutoModelForSequenceClassification.from_pretrained("bucketresearch/politicalBiasBERT")
labels = ["Left", "Center", "Right"]


class Article(BaseModel):
    text: str


@app.post("/models")
def ask_models(article: Article):


    inputs = tokenizer(article.text, return_tensors="pt", max_length=512, truncation=True, padding=True)
    outputs = classifier(**inputs)
    probs = torch.softmax(outputs.logits, dim=1)[0]

    bias_idx = torch.argmax(probs).item()
    classified_bias = labels[bias_idx]

    probabilities = {
        "left": float(probs[0]),
        "center":  float(probs[1]),
        "right": float(probs[2]),
    }
    print(classified_bias)
    print(probabilities)

    # classify_prompt = f"""
    #     Classify the political bias of the following article. Choose exactly ONE of these words: Left, Center, Right.
    #     Focus on **the perspective, tone, and framing** of the article, not just keywords like names or policies.
    #     Put the bias word **only on the first line**, nothing else.
    #     Then, on the following lines, provide exactly 3 one-sentence very brief bullet points summarizing the article, each starting with a dash on a new line.
    #     Article:
    #     {article.text}
    #     """
    
    # #  "model": "mistral",
    # model_response = requests.post(OLLAMA_URL, json={
    #     "model": "mistral",
    #     "prompt": classify_prompt,
    #     "stream": False
    # })



    # response = model_response.json().get("response", "")
    # lines = response.splitlines()
    # bias = lines[0].strip() if lines else ""
    # bullet_points = [line.strip() for line in lines[1:] if line.strip()]

    # # Return as dictionary
    # result = {
    #     "bias": bias,
    #     "bullet_points": bullet_points
    # }

    # return result

    # classified_bias = classify_response.json().get("response", "").strip()

    #####################################################################################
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

    response = summarized_response.json().get("response", "")
    lines = response.splitlines()
    bias = lines[0].strip() if lines else ""
    bullet_points = [line.strip() for line in lines[1:] if line.strip()]
    

    print(bullet_points)
    return {
        "bias": classified_bias,
        "bullet_points": []
    }