import pandas as pd


class ExcelEngine:

    def __init__(self, file):
        self.file = file
        self.workbook = pd.ExcelFile(file)

    def get_sheets(self):
        return self.workbook.sheet_names

    def load_sheet(self, sheet):
        return pd.read_excel(self.file, sheet_name=sheet)

    def generate_metadata(self, df):

        meta = {
            "rows": df.shape[0],
            "columns": df.shape[1],
            "column_names": list(df.columns),
            "dtypes": df.dtypes.astype(str).to_dict(),
            "sample_data": df.head(10).to_dict(),
        }

        return meta