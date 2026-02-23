import os
import json
import urllib.request
import urllib.error
import ssl

def load_env_manual():
    """Loads variables from .env manually so we don't need pip packages."""
    if os.path.exists(".env"):
        with open(".env", "r") as f:
            for line in f:
                if "=" in line and not line.strip().startswith("#"):
                    key, val = line.strip().split("=", 1)
                    os.environ[key.strip()] = val.strip()

load_env_manual()
api_key = os.getenv("GEMINI_API_KEY")

def generate_unit_test(function_code):
    """
    Sends the code directly to the FREE Google Gemini REST API.
    Bypasses the need for any pip packages and skips SSL verification.
    """
    if not api_key:
        return "Error: GEMINI_API_KEY not found in .env file."

    # For Gemini, we combine the system rules and the user prompt into one strict instruction
    prompt = \
        f"""You are a Python unit test generator tool. 
        STRICT RULES:
        - Generate ONLY valid Python unit tests.
        - Use the unittest framework.
        - Output MUST be raw Python code only.
        - Do NOT include markdown (e.g., no ```python).
        - Do NOT include explanations.
        - Do NOT include comments outside the test code.
        - Do NOT include extra text.
        Generate comprehensive unit tests for the following Python function:
        {function_code}"""

    # Hit the free Gemini 1.5 Flash endpoint
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key={api_key}"
    headers = {
        "Content-Type": "application/json"
    }
    
    # Gemini requires a slightly different JSON structure than OpenAI
    data = {
        "contents": [{
            "parts": [{"text": prompt}]
        }],
        "generationConfig": {
            "temperature": 0.0 # Strict, deterministic output
        }
    }

    req = urllib.request.Request(url, data=json.dumps(data).encode("utf-8"), headers=headers, method="POST")
    
    # Bypass the Windows SSL certificate blocker
    context = ssl._create_unverified_context()
    
    try:
        with urllib.request.urlopen(req, context=context) as response:
            result = json.loads(response.read().decode("utf-8"))
            
            # Extract the text from Gemini's response structure
            output = result["candidates"][0]["content"]["parts"][0]["text"].strip()
            
            # Forcefully strip markdown if the AI disobeys the prompt
            if output.startswith("```python"):
                output = output[9:].strip()
            elif output.startswith("```"):
                output = output[3:].strip()
                
            if output.endswith("```"):
                output = output[:-3].strip()
                
            return output

    except urllib.error.URLError as e:
        return f"Error: Failed to connect to API. Details: {str(e)}"