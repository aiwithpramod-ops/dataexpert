def run_generated_code(df, code):

    local_vars = {"df": df}

    try:
        exec(code, {}, local_vars)
        return local_vars["df"], None
    except Exception as e:
        return df, str(e)