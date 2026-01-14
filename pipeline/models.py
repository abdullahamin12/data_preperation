from langchain_community.llms import Ollama
from pipeline import config
import requests
import base64

def get_main_llm():
    """
    Returns the LangChain connection to the local Llama-3.
    """
    return Ollama(
        base_url=config.OLLAMA_BASE_URL,
        model=config.LLM_MODEL_NAME
    )

def describe_image(image_path):
    """
    Sends an image to the local LLaVA model via the Ollama API.
    """
    api_url = f"{config.OLLAMA_BASE_URL}/api/generate"
    
    try:
        # 1. Encode image to Base64
        with open(image_path, "rb") as image_file:
            encoded_string = base64.b64encode(image_file.read()).decode('utf-8')

        # 2. Prepare Payload
        payload = {
            "model": config.VISION_MODEL_NAME,
            "prompt": "Describe this technical diagram in detail. Mention components, connections, and labels.",
            "images": [encoded_string],
            "stream": False
        }

        # 3. Send Request
        response = requests.post(api_url, json=payload)
        
        if response.status_code == 200:
            return response.json().get("response", "[No response from LLaVA]")
        else:
            return f"[Error: Ollama returned {response.status_code}]"

    except Exception as e:
        return f"[Connection Error: Is Ollama running? {e}]"
    