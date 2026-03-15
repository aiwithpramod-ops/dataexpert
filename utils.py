import re

def clean_llm_code(code: str) -> str:

    code = re.sub(r"```python", "", code)
    code = re.sub(r"```", "", code)

    # prevent dataframe recreation
    code = re.sub(r"df\s*=\s*pd\.DataFrame\(.*?\)", "", code)

    # remove fig.show()
    code = code.replace("fig.show()", "")

    return code.strip()