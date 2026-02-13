import requests
import json


# base url for Ollama API
url = "http://localhost:11434/api/chat"

## Input prompt
payload = {
        "model": "gemma3:latest",
        "messages": [{"role": "user", "content": "What is llm for sql"}]
}

## Send a HTTP request with streaming
response = requests.post(url, json=payload, stream=True)

# Check the response status
if response.status_code == 200:
    print("Streaming response from Ollama:")
    for line in response.iter_lines(decode_unicode=True):
        if line: #Ignore empty lines
            try:
                # Parse each line as a JSON object
                json_data = json.loads(line)
                #Extract and print the obtained msg
                if "message" in json_data and "content" in json_data["message"]:
                    print(json_data["message"]["content"], end="")
            except json.JSONDecodeError:
                print(f"\nFailed to parse line : {line}")
    print() # newline
else:
    print("Error")
