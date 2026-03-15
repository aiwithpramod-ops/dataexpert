import requests
from utils import clean_llm_code

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "llama3"


def ask_ollama(metadata, request):

    prompt = f"""
You are a Python data analyst.

Dataset metadata:
{metadata}

User request:
{request}

Environment:
- df : pandas dataframe (ALREADY LOADED)
- metadata : dataset metadata
- pandas = pd
- numpy = np
- plotly.express = px
- plotly.graph_objects = go

Rules:
- NEVER recreate the dataframe
- NEVER do df = pd.DataFrame(...)
- ALWAYS use the existing df
- charts must be stored in variable 'fig'
- do not use fig.show()
- return executable python code only
- no markdown
- dataframe variable name is df
- you may use pandas, numpy, plotly, matplotlib
- if creating charts assign them to variable 'fig'
- if returning tables keep them as dataframe
- do not use markdown
- do not explain anything
- return executable python code only
"""

    payload = {
        "model": MODEL,
        "prompt": prompt,
        "stream": False
    }

    response = requests.post(OLLAMA_URL, json=payload)

    text = response.json()["response"]

    return clean_llm_code(text)