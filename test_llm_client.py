import ollama


# Initialize the Ollam client
client = ollama.Client()

#Define the model and a prompt
model = "llama2"
prompt = "recitez le Credo de Nicee Constantinople"

# Send the query to the model
response = client.generate(model=model, prompt=prompt)

#Print the response from the model
print("Response from Ollama:\n")
print(response.response)
