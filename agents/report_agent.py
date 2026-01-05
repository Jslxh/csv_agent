# agents/report_agent.py

import json
from datetime import datetime


class ReportAggregatorAgent:
    def __init__(
        self,
        df,
        schema: dict,
        statistics: dict,
        missing_values: dict,
        anomalies: dict
    ):
        self.df = df
        self.schema = schema
        self.statistics = statistics
        self.missing_values = missing_values
        self.anomalies = anomalies

    def generate(self) -> dict:
        report = {
            "generated_at": datetime.utcnow().isoformat(),
            "dataset_info": {
                "rows": self.df.shape[0],
                "columns": self.df.shape[1]
            },
            "schema": self.schema,
            "statistics": self.statistics,
            "missing_values": self.missing_values,
            "anomalies": self.anomalies
        }

        return report

    def save(self, file_path: str):
        report = self.generate()

        with open(file_path, "w", encoding="utf-8") as f:
            json.dump(report, f, indent=4)

        return file_path
