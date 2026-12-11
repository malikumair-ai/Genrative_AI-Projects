from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableLambda
from llm import get_llm

# Rules shared by every agent
COMMON_RULES = (
    "Reply in the same language the user writes in (English, Urdu or Roman Urdu). "
    "Keep book names and author names in English. "
    "The output is shown in a terminal: NEVER use markdown tables or the | character; "
    "use short headings and simple bullet points instead."
)


def strip_tables(text: str) -> str:
    """Convert any markdown table rows into plain bullet lines."""
    lines = []
    for line in text.splitlines():
        if line.strip().startswith("|"):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            # Skip the separator row (---|---)
            if all(set(c) <= set("-: ") for c in cells):
                continue
            lines.append("  • " + " — ".join(c for c in cells if c))
        else:
            lines.append(line)
    return "\n".join(lines)


def build_chain(system_prompt: str, temperature: float = 0.3):
    """Build a prompt -> LLM -> text chain for one agent."""
    prompt = ChatPromptTemplate.from_messages([
        ("system", system_prompt + "\n\n" + COMMON_RULES + "\n\nBook passages:\n{context}"),
        ("human", "{question}"),
    ])
    return prompt | get_llm(temperature) | StrOutputParser() | RunnableLambda(strip_tables)
