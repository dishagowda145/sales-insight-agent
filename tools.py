import pathlib, sqlite3

def run_sql(query: str) -> str:
    """Run one read-only SQLite SELECT on table sales(month 'YYYY-MM', region, product, units, revenue)."""
    try:
        db = sqlite3.connect("file:sales.db?mode=ro", uri=True)
        try:
            cur = db.execute(query)
            cols = [c[0] for c in cur.description or []]
            return str([cols] + cur.fetchmany(50))
        finally:
            db.close()
    except Exception as e:
        return f"SQL error: {e}"

def detect_drops(threshold_pct: float = 20) -> str:
    """Find region-months whose revenue fell more than threshold_pct versus the previous month."""
    return run_sql(f"""WITH m AS (SELECT region, month, SUM(revenue) r FROM sales GROUP BY 1,2),
    c AS (SELECT *, LAG(r) OVER (PARTITION BY region ORDER BY month) p FROM m)
    SELECT region, month, ROUND(100.0*(p-r)/p,1) AS drop_pct FROM c
    WHERE 100.0*(p-r)/p > {float(threshold_pct)}""")

def search_docs(question: str) -> str:
    """Search company notes (promotions, supply issues) to explain WHY numbers changed."""
    from langchain_community.vectorstores import FAISS
    from langchain_openai import OpenAIEmbeddings
    texts = [p.read_text() for p in pathlib.Path("docs").glob("*.txt")]
    store = FAISS.from_texts(texts, OpenAIEmbeddings())
    return "\n---\n".join(d.page_content for d in store.similarity_search(question, k=2))
