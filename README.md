# Sales Insight Agent
LangGraph agent that answers sales questions with SQL, document search and drop detection.
Data and notes are synthetic.

## Run
    python -m venv venv && source venv/bin/activate   # Windows: venv\Scripts\activate
    pip install -r requirements.txt
    cp .env.example .env      # Windows: copy .env.example .env  (then add your key)
    python data.py
    streamlit run ui.py       # or: uvicorn api:app --reload
    python evaluate.py

## Docker
    docker build -t sales-agent .
    docker run --env-file .env -p 8000:8000 sales-agent

## Next steps
Add a forecast, grow the test set from 9 to 30 questions, pin package versions.
