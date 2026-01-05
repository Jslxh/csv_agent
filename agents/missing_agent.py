import pandas as pd

class MissingValuesAgent:
    def __init__(self,df:pd.DataFrame):
        self.df = df
    
    def analyze(self) -> dict:
        result = {
            "null_summary":{},
            "full_null_rows":[],
            "duplicate_rows":[]
        }

        total_rows = len(self.df)
        for col in self.df.columns:
            null_count = int(self.df[col].isnull().sum())
            null_percentage = round((null_count/total_rows)*100,2)
            result["null_summary"][col] = {
                "null_count":null_count,
                "null_percentage":null_percentage
            }
        
        full_null_mask = self.df.isnull().all(axis=1)
        result["full_nulll_rows"] = self.df[full_null_mask].index.tolist()
        
        duplicate_mask = self.df.duplicated()
        result["duplicate_rows"] = self.df[duplicate_mask].index.tolist()
        
        return result