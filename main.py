# main.py

from agents.loader import CSVLoaderAgent
from agents.schema_agent import SchemaAnalyzerAgent
from agents.stats_agent import StatisticsAgent
from agents.missing_agent import MissingValuesAgent
from agents.anomaly_agent import AnomalyDetectionAgent
from agents.report_agent import ReportAggregatorAgent

if __name__ == "__main__":
    loader = CSVLoaderAgent("data/sample.csv")
    df = loader.load()

    schema = SchemaAnalyzerAgent(df).analyze()
    
    stats = StatisticsAgent(df,schema["numeric_columns"]).compute()
    
    missing_report = MissingValuesAgent(df).analyze()

    anomalies = AnomalyDetectionAgent(df,schema["numeric_columns"]).detect()

    report_agent = ReportAggregatorAgent(
        df = df,
        schema = schema,
        statistics = stats,
        missing_values = missing_report,
        anomalies = anomalies
    )
    
    report_path = report_agent.save("output/analysis_report.json")

    from agents.chatbot_agent import ChatbotAgent

    chatbot = ChatbotAgent("output/analysis_report.json")
print("\n🤖 CSV Analysis Chatbot")
print("Ask questions about the dataset. Type 'exit' to quit.\n")

while True:
    question = input("👤 You: ").strip()

    if question.lower() == "exit":
        print("🤖 Agent: Bye! 👋")
        break

    if not question:
        print("🤖 Agent: Please ask a question about the dataset.")
        continue

    answer = chatbot.ask(question)
    print(f"🤖 Agent: {answer}\n")



