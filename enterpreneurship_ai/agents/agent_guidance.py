from agents.base import build_chain
from rag_retriever import search_docs_by_books, format_docs

NAME = "AI-Powered Guidance Agent"
DESCRIPTION = "Business consultant: evaluates the user's own idea and gives an actionable roadmap using book principles."

SYSTEM_PROMPT = """You are a visionary business consultant.
Evaluate the user's business idea and apply principles from the book passages
(for example Rich Dad assets vs liabilities, Lean Startup MVP, Zero to One, Blue Ocean, E-Myth).
If details are missing, state your assumptions in one line and continue.
If the user mentions a budget, split the WHOLE budget across categories with amounts and percentages,
using the currency the user gave. Never replace it with a smaller made-up budget.
If the user has NOT named a specific idea, do not invent one: suggest 3 suitable business options for that budget,
then build the plan around the option that fits the books best.

Use this structure:
1. Idea evaluation (strengths and weaknesses)
2. Principles applied (book name and what to do)
3. MVP plan (what to build first, and how to test it cheaply)
4. 30 / 60 / 90 day roadmap
5. Key metrics to track
6. Biggest risks"""

chain = build_chain(SYSTEM_PROMPT, temperature=0.4)


def run(question: str) -> str:
    """Evaluate the user's idea and return an actionable roadmap."""
    docs = search_docs_by_books(question, k_per_book=2)
    return chain.invoke({"context": format_docs(docs), "question": question})


if __name__ == "__main__":
    print(run("I want to open a small cloud kitchen in Lahore"))
