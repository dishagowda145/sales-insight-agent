import logging, os, time
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langgraph.checkpoint.memory import MemorySaver
from langgraph.prebuilt import create_react_agent
from tools import run_sql, detect_drops, search_docs

load_dotenv()
logging.basicConfig(filename="agent.log", level=logging.INFO, format="%(asctime)s %(message)s")

PROMPT = """You are a sales analyst. Data covers Jan to Nov 2026, amounts in INR.
Plan the steps, get every number from a tool, and use search_docs for reasons.
If the data or notes do not support an answer, say so. Show the key numbers."""

agent = create_react_agent(ChatOpenAI(model=os.getenv("MODEL", "gpt-4o-mini"), temperature=0),
                           [run_sql, detect_drops, search_docs],
                           prompt=PROMPT, checkpointer=MemorySaver())

def ask(question: str, session: str = "default") -> str:
    start = time.time()
    out = agent.invoke({"messages": [("user", question)]},
                       {"configurable": {"thread_id": session}, "recursion_limit": 15})
    for msg in out["messages"]:
        for call in getattr(msg, "tool_calls", []):
            logging.info("session=%s tool=%s args=%s", session, call["name"], call["args"])
    answer = out["messages"][-1].content
    logging.info("session=%s q=%r seconds=%.1f", session, question, time.time() - start)
    return answer
