import traceback
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go


def execute_ai_code(df, metadata, code):

    local_vars = {
        "df": df,
        "metadata": metadata,
        "pd": pd,
        "np": np,
        "px": px,
        "go": go
    }

    try:

        exec(code, {}, local_vars)

        outputs = {
            "dataframes": [],
            "figures": [],
            "objects": {}
        }

        for name, value in local_vars.items():

            if isinstance(value, pd.DataFrame):
                outputs["dataframes"].append(value)

            elif "plotly" in str(type(value)).lower():
                outputs["figures"].append(value)

            else:
                outputs["objects"][name] = value

        return outputs, None

    except Exception:

        return None, traceback.format_exc()