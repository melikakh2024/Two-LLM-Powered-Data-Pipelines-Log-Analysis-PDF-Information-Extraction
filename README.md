# Local LLM Data Extraction Pipeline



# project Overview:
This project utilizes Ollama (Llama 3.2) for automated data extraction from unstructured PDFs and log files. Data ingestion from non-standard sources is historically a major bottleneck in data engineering pipelines. By leveraging a local LLM constrained by strict Pydantic schemas, this pipeline accelerates data ingestion while ensuring deterministic and validated JSON outputs.


# challneges and solutions:


## Challenges:
Traditional data ingestion from logs and PDFs requires complex Regex logic and manual parsing.

Handcrafted regex scripts are time-consuming to maintain and highly error-prone.

Malformed or unexpected inputs often break the downstream data pipeline.

## Solution & Benefits:
By prompting a local LLM with structured schemas, we address these challenges effectively:

Eliminates Rigid Regex: No need for complex, hardcoded string manipulation.

Faster Ingestion: Drastically reduces development time for processing PDFs and logs.

Deterministic Outputs: Enforces strict Pydantic schemas to ensure LLM responses strictly conform to expected data types, routing bad records to error logs.


-



# Architecture:
LLM project
|----- pdf codes
|       |----- pydanpdf.py
|       |----- pdfllm.py
|
|----- Logfiles Codes
|       |------- main.py
|       |------- llm.py
|
|------app.log
|------service_invoice.pdf
|------ response pdf
|       |------ success.jsonl
|       |------ error.txt
|
|-------response log file
|       |----- clean.txt
|       |------ all.jsonl
|

# Quick run
uv init
uv add pydantic pypdf
ollama pull llama3.2