import pandas as pd

class ExcelParser:

    def __init__(self, file):
        self.file = file
        self.workbook = pd.ExcelFile(file)

    def get_sheet_names(self):
        return self.workbook.sheet_names

    def load_sheet(self, sheet_name):
        return pd.read_excel(self.file, sheet_name=sheet_name)

    def get_metadata(self, df):
        return {
            "rows": df.shape[0],
            "columns": df.shape[1],
            "column_names": list(df.columns),
            "preview": df.head(10).to_dict()
        }

    def get_summary(self, df):
        return df.describe(include="all")