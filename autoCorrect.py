import requests
from code_executor import execute_ai_code
from utils import clean_llm_code

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "llama3"


def ask_ollama_fix(code, error, metadata):
    """
    Ask Ollama to fix broken python code
    """

    prompt = f"""
You are a senior Python data engineer.

The following Python code failed.

CODE:
{code}

ERROR:
{error}

DATASET METADATA:
{metadata}

Fix the code.

Rules:
- dataframe variable name is df
- metadata variable is available
- pandas = pd
- numpy = np
- plotly.express = px
- plotly.graph_objects = go
- return ONLY executable python code
- do not include markdown
"""

    payload = {
        "model": MODEL,
        "prompt": prompt,
        "stream": False
    }

    response = requests.post(OLLAMA_URL, json=payload)

    fixed_code = response.json()["response"]

    return clean_llm_code(fixed_code)


def run_with_auto_correction(df, metadata, code, max_retries=3):
    """
    Execute AI code with automatic error correction
    """

    attempt = 0
    current_code = code

    while attempt <= max_retries:

        outputs, error = execute_ai_code(df, metadata, current_code)

        if error is None:
            return outputs, current_code, None

        print(f"AI code failed, retry {attempt+1}")

        fixed_code = ask_ollama_fix(current_code, error, metadata)

        current_code = fixed_code
        attempt += 1

    return None, current_code, error