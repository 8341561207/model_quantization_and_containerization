
import requests

# Ollama configuration
# OLLAMA_URL = "http://localhost:11434/api/generate"
OLLAMA_URL = "http://host.docker.internal:11434/api/generate"
# MODEL = "gemma3:270m"
MODEL = "hf.co/Open4bits/gemma-3-270m-it-gguf:Q4_K_M"
# Read the text file
file_path = "sample.txt"

with open(file_path, "r", encoding="utf-8") as file:
    file_content = file.read()

print("Application Version: 2.0 - CI/CD Test")
print("File successfully read!")
print("hello")

# Ask a question about the file
question = input("\nAsk a question about the file: ")

# Combine file content and question
prompt = f"""
You are a document analysis assistant.

Use the following document to answer the question.

DOCUMENT:
{file_content}

QUESTION:
{question}

Answer only using information from the document.
"""

# Send request to Ollama
payload = {
    "model": MODEL,
    "prompt": prompt,
    "stream": False
}

response = requests.post(OLLAMA_URL, json=payload)
response.raise_for_status()

result = response.json()



# 7. Display generated answer
print("\n========== GEMMA RESPONSE ==========")
print(result["response"])

# 8. Extract performance statistics
total_duration = result.get("total_duration", 0)
load_duration = result.get("load_duration", 0)
prompt_eval_count = result.get("prompt_eval_count", 0)
prompt_eval_duration = result.get("prompt_eval_duration", 0)
eval_count = result.get("eval_count", 0)
eval_duration = result.get("eval_duration", 0)

print("\n========== PERFORMANCE REPORT ==========")

print("Total Duration:", total_duration)
print("Load Duration:", load_duration)
print("Prompt Eval Count:", prompt_eval_count)
print("Prompt Eval Duration:", prompt_eval_duration)
print("Eval Count:", eval_count)
print("Eval Duration:", eval_duration)