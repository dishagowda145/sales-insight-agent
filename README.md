# Sales Insight Agent

An AI agent that answers business questions about sales in plain English, such as *"Why did South sales drop in November?"*

## Features
- Queries a SQLite database with read-only SQL
- Detects month-on-month revenue drops
- Searches business notes (RAG with FAISS) to explain changes
- Remembers follow-up questions within a session
- Logs questions, tool calls and response time

## Tech Stack
Python, LangGraph, LangChain, OpenAI API, FAISS, SQLite, FastAPI, Streamlit, Docker

## Project Structure
| File | Purpose |
|---|---|
| `data.py` | Creates the sample database |
| `tools.py` | SQL, drop detection and document search |
| `agent.py` | Agent, memory and logging |
| `api.py` | REST API (`POST /ask`) |
| `ui.py` | Chat interface |
| `evaluate.py` | Accuracy and response time tests |
| `docs/` | Business notes |

## Getting Started
```bash
pip install -r requirements.txt
cp .env.example .env   # add your OpenAI API key
python data.py
streamlit run ui.py
```

For the API, run `uvicorn api:app --reload`. For tests, run `python evaluate.py`.

## Data
All sales data and notes are **synthetic**, created for demonstration.

## Roadmap
- Sales forecasting
- Larger evaluation set (30+ questions)
- Pinned dependency versions

## Author
**Disha A** · [GitHub](https://github.com/dishagowda145) · [LinkedIn](https://linkedin.com/in/disha-a-85b92934b)
