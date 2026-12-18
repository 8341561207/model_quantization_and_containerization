
import requests

# Ollama configuration
# OLLAMA_URL = "http://localhost:11434/api/generate"
OLLAMA_URL = "http://host.docker.internal:11434/api/generate"
# MODEL = "gemma3:270m"
MODEL = "hf.co/Open4bits/gemma-3-270m-it-gguf:Q4_K_M"
# Read the text file
file_path = "notes/sample.txt"





def read_document(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        return file.read()

def build_prompt(file_content, question):
    return f"""
                You are a document analysis assistant.
                
                Use the following document to answer the question.
                
                DOCUMENT:
                {file_content}
                
                QUESTION:
                {question}
                
                Answer only using information from the document.
            """    




def main():
    print("Application Version: 2.0 - CI/CD Test")
    print("File successfully read!")
    print("hello")

    file_content = read_document(file_path)

    question = input("\nAsk a question about the file: ")

    prompt = build_prompt(file_content, question)

    payload = {
        "model": MODEL,
        "prompt": prompt,
        "stream": False
    }

    response = requests.post(OLLAMA_URL, json=payload)
    response.raise_for_status()

    result = response.json()

    print("\n========== GEMMA RESPONSE ==========")
    print(result["response"])

    print("\n========== PERFORMANCE REPORT ==========")

    for key in [
        "total_duration",
        "load_duration",
        "prompt_eval_count",
        "prompt_eval_duration",
        "eval_count",
        "eval_duration"
    ]:
        print(f"{key}:", result.get(key, 0))


if __name__ == "__main__":
    main()
