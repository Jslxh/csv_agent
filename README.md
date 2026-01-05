# CSV Agent – General-Purpose CSV Analysis & Chatbot Assistant

CSV Agent is a modular, AI-assisted data analysis system that automatically inspects, analyzes, and summarizes CSV datasets.  
It converts raw tabular data into a structured analysis report and enables natural-language question answering through a controlled, JSON-grounded chatbot powered by Gemini 2.5 Flash.

The system is dataset-agnostic, scalable, and designed with production-grade separation between deterministic computation and AI explanation.

---

## Features

* Automatic CSV Ingestion – Loads any CSV dataset without hardcoded assumptions
* Dynamic Schema Inference – Detects numeric, categorical, datetime, mixed, and invalid columns
* Statistical Analysis – Computes mean, median, mode, standard deviation, min, and max for numeric columns
* Missing Value Detection – Identifies null counts, percentages, full-null rows, and duplicate rows
* Anomaly Detection – Detects outliers using the IQR method for numeric features
* Structured JSON Reporting – Generates a single source-of-truth analysis report (`analysis_report.json`)
* Chatbot-Style Q&A Interface – Answers dataset questions using Gemini 2.5 Flash, strictly grounded in the analysis JSON
* Hallucination-Safe Design – LLM is used only for explanation, never for computation
* Terminal Chatbot (Primary) – Stable, demo-safe conversational interface
* Streamlit Chatbot (Optional) – Web-based chatbot UI for interactive demos

---

## Architecture Overview

```text
CSV File
↓
CSV Loader Agent
↓
Schema Analyzer Agent
↓
Statistics / Missing / Anomaly Agents
↓
analysis_report.json (Single Source of Truth)
↓
Gemini 2.5 Flash (Explanation Only)
↓
Chatbot Interface (Terminal / Streamlit)
```
---

## Project Structure

```text
csv_agent/
│
├── agents/
│ ├── loader.py # CSV loading logic
│ ├── schema_agent.py # Schema inference
│ ├── stats_agent.py # Statistical analysis
│ ├── missing_agent.py # Missing & duplicate detection
│ ├── anomaly_agent.py # Outlier detection (IQR)
│ ├── report_agent.py # JSON report aggregation
│ └── chatbot_agent.py # Gemini-powered Q&A layer
│
├── data/ # CSV datasets (not committed)
├── output/
│ └── analysis_report.json # Generated analysis report
│
├── main.py # Terminal chatbot entry point
├── app.py # Streamlit chatbot (optional)
├── requirements.txt
├── .gitignore
└── README.md
```

---

## Getting Started

### 1. Install Dependencies

```bash
pip install -r requirements.txt

```

### 2. Set Gemini API Key

Create an API key from:
https://ai.google.dev

Set it as an environment variable.

**Windows (PowerShell):**

```bash

setx GOOGLE_API_KEY "YOUR_API_KEY"

```

Restart the terminal after setting the key.


### 3. Add Dataset

Place your CSV file inside the `data/` folder.

Example:
```bash

data/<filename>.csv

```

### 4. Run the Terminal Chatbot

```bash

python main.py

```

You will see:
🤖 CSV Analysis Chatbot
Ask questions about the dataset. Type 'exit' to quit.


---

## Example Chatbot Questions
```text
How many rows and columns are there in the dataset?
Which columns are numeric?
Which columns have missing values?
Are there any anomalies in sales?
Give me a summary of the dataset
```

## Streamlit Web Chatbot (Optional)

```bash
python -m streamlit run app.py


Open in browser: http://localhost:8501
```
Note: Web usage may be affected by Gemini API rate limits.

If the chatbot shows “quota exceeded”, wait a minute or use a fresh API key.

