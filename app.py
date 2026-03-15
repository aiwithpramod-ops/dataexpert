import streamlit as st
import pandas as pd
import io
from autoCorrect import run_with_auto_correction
from excel_engine import ExcelEngine
from ollama_client import ask_ollama
from code_executor import execute_ai_code

st.set_page_config(layout="wide")

st.title("AI Excel Analyst (Ollama Powered)")

uploaded_file = st.file_uploader("Upload Excel file", type=["xlsx"])


if uploaded_file:

    engine = ExcelEngine(uploaded_file)

    sheets = engine.get_sheets()

    sheet = st.selectbox("Select Sheet", sheets)

    df = engine.load_sheet(sheet)

    st.subheader("Preview")

    st.dataframe(df.head())

    metadata = engine.generate_metadata(df)

    st.subheader("Dataset Metadata")

    st.json(metadata)

    user_request = st.text_area(
        "What do you want to do with the Excel data?",
        placeholder="examples: create pie chart, group by region, clean nulls"
    )

    if st.button("Run AI Analysis"):

        with st.spinner("AI thinking..."):

            code = ask_ollama(metadata, user_request)

        st.subheader("Generated Code")

        st.code(code)

        outputs, fixed_code, error = run_with_auto_correction(df, metadata, code)

        if fixed_code != code:
            st.subheader("AI Corrected Code")

            st.code(fixed_code)

        else:

            if outputs["figures"]:

                st.subheader("Charts")

                for fig in outputs["figures"]:
                    st.plotly_chart(fig)

            if outputs["dataframes"]:

                st.subheader("Tables")

                for table in outputs["dataframes"]:
                    st.dataframe(table)

                    buffer = io.BytesIO()

                    with pd.ExcelWriter(buffer, engine="openpyxl") as writer:
                        table.to_excel(writer, index=False)

                    st.download_button(
                        "Download Result",
                        buffer.getvalue(),
                        file_name="result.xlsx"
                    )