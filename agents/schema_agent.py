import pandas as pd
import warnings
warnings.filterwarnings("ignore", category=UserWarning)

class SchemaAnalyzerAgent:
    def __init__(self,df:pd.DataFrame):
        self.df = df
    
    def analyze(self) -> dict:
        schema = {
            "numeric_columns":[],
            "categorical_columns":[],
            "datetime_columns":[],
            "mixed_columns":[],
            "invalid_columns":[]
        }
    
        for col in self.df.columns:
            series = self.df[col]
            if series.isnull().all():
                schema["invalid_columns"].append(col)
                continue
            non_null =series.dropna()

            numeric_converted = pd.to_numeric(non_null,errors="coerce")
            if numeric_converted.notnull().all():
                schema["numeric_columns"].append(col)
                continue
                
            datetime_converted = pd.to_datetime(non_null,errors="coerce")
            if datetime_converted. notnull().all():
                schema["datetime_columns"].append(col)
                continue
        
            if numeric_converted.notnull().any():
                schema["mixed_columns"].append(col)
            else:
                schema["categorical_columns"].append(col)
        
        return schema