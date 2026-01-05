import pandas as pd

class AnomalyDetectionAgent:
    def __init__(self,df:pd.DataFrame,numeric_columns:list):
        self.df = df
        self.numeric_columns = numeric_columns

    def detect(self) -> dict:
        anomalies = {}

        for col in self.numeric_columns:
            series = self.df[col].dropna()
            
            if series.empty or series.nunique() < 2:
                anomalies[col] = {
                    "outlier_count":0,
                    "outlier_indices":[]
                }
                continue
            q1 = series.quantile(0.25)
            q3 = series.quantile(0.75)
            iqr = q3 - q1
            lower_bound = q1 - (1.5 * iqr)
            upper_bound = q3 + (1.5 * iqr)
            
            outlier_mask = (self.df[col] < lower_bound)|(self.df[col] > upper_bound)
            outlier_indices = self.df[outlier_mask].index.tolist()
            
            anomalies[col] = {
                "outlier_count":len(outlier_indices),
                "outlier_indices":outlier_indices
            }

        return anomalies