import json
import os

# FAQ database
with open("faq.json", "r", encoding="utf-8") as f:
    faq = json.load(f)

def predict(message):
    for item in faq:
        if item["question"].lower() in message.lower():
            return item["answer"]
    return "Javob topilmadi"
