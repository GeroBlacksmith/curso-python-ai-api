import json

import requests

def generate_response(model_name, prompt_text):
    """
    Generate a response from the Ollama API using /api/generate endpoint.

    Args:
    """
    api_url =  "http://127.0.0.1:11434/api/generate"
    payload = {"model": model_name, "prompt":prompt_text, "stream":False }
    headers = {"Context-Type":"application/json"}
    try:
        response = requests.post(api_url, headers=headers, data=json.dumps(payload))
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error contacting Ollama API: {e}")
        return None


if __name__ == "__main__":
    model = "gemma3:4-it-qat"
    prompt = input("Enter your promt: ")
    result = generate_response(model, prompt)
    if result:
        print("API response")
        print(json.dumps(result, index=2))
        print("\nGenerated Response Text:")
        print(result.get("Response", "No response text found"))
