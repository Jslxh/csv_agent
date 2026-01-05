import pandas as pd

class StatisticsAgent:
    def __init__(self,df:pd.DataFrame,numeric_columns:list):
        self.df = df
        self.numeric_columns = numeric_columns

    def compute(self) -> dict:
        stats = {}

        for col in self.numeric_columns:
            series = self.df[col].dropna()

            if series.empty:
                stats[col] ={
                    "mean":None,
                    "median":None,
                    "mode":None,
                    "std":None,
                    "min":None,
                    "max":None
                }
                continue

            stats[col] ={
                "mean": round(float(series.mean()),2),
                "median": float(series.median()),
                "mode": float(series.mode().iloc[0] if not series.mode().empty else None),
                "std": round(float(series.std()),4),
                "min": float(series.min()),
                "max": float(series.max())
            }

        return stats
            