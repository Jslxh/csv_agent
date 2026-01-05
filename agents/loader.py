import pandas as pd
import os

class CSVLoaderAgent:
    def __init__(self,file_path: str):
        self.file_path = file_path

    def load(self) -> pd.DataFrame:
        if not os.path.exists(self.file_path):
            raise FileNotFoundError(f"File not found: {self.file_path}")
        
        try:
            df = pd.read_csv(self.file_path,encoding="utf-8")
        except UnicodeDecodeError:
            try:
                df = pd.read_csv(self.file_path,encoding="ISO-8859-1")
            except Exception as e:
                raise Exception(f"Failed to load CSV file: {e}")
        if df.empty:
            raise ValueError("CSV file is empty")
        return df