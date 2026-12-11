import json
import re
from llm import get_llm
from agents import (
    agent_learning,
    agent_search,
    agent_compare,
    agent_insights,
    agent_personalize,
    agent_guidance,
)

# Key -> agent module (each module has NAME, DESCRIPTION and run())
AGENTS = {
    "learning": agent_learning,
    "search": agent_search,
    "compare": agent_compare,
    "insights": agent_insights,
    "personalize": agent_personalize,
    "guidance": agent_guidance,
}
KEYS = list(AGENTS.keys())


def route(query: str) -> list:
    """Ask the LLM which 1-3 agents should handle the query."""
    descriptions = "\n".join(f"- {k}: {m.DESCRIPTION}" for k, m in AGENTS.items())
    prompt = (
        "You are a router for an entrepreneurship book assistant.\n"
        f"Available agents:\n{descriptions}\n\n"
        "Pick the 1 to 3 agents that best answer the user's query. "
        'Reply ONLY with JSON like {"agents": ["search", "compare"]}.\n\n'
        f"User query: {query}"
    )
    try:
        text = get_llm(0).invoke(prompt).content
        data = json.loads(re.search(r"\{.*\}", text, re.DOTALL).group(0))
        picked = [k for k in dict.fromkeys(data["agents"]) if k in AGENTS][:3]
    except Exception:
        picked = []

    # Fall back to the search agent if routing fails
    return picked or ["search"]


def run_agents(keys: list, query: str) -> None:
    """Run the chosen agents one by one and print their answers."""
    for key in keys:
        agent = AGENTS[key]
        print(f"\n{'=' * 60}\n🤖 {agent.NAME}\n{'=' * 60}")
        try:
            print(agent.run(query))
        except Exception as e:
            print(f"❌ {agent.NAME} failed: {e}")


def choose_mode() -> str:
    """Show the menu and return the selected mode (auto or an agent key)."""
    print("\nSelect a mode:")
    print("  0. Auto (the system picks the best agents for your query)")
    for i, key in enumerate(KEYS, start=1):
        print(f"  {i}. {AGENTS[key].NAME}")
    print("  q. Quit")

    while True:
        choice = input("\nYour choice: ").strip().lower()
        if choice in ("q", "quit", "exit"):
            return "quit"
        if choice == "0":
            return "auto"
        if choice.isdigit() and 1 <= int(choice) <= len(KEYS):
            return KEYS[int(choice) - 1]
        print("Invalid choice, try again.")


def main() -> None:
    print("\n📚 Entrepreneurship AI Assistant")
    print("Type /menu to change mode, exit to quit.")

    mode = choose_mode()
    while mode != "quit":
        label = "Auto" if mode == "auto" else AGENTS[mode].NAME
        try:
            query = input(f"\n[{label}] You: ").strip()
        except (KeyboardInterrupt, EOFError):
            break

        if not query:
            continue
        if query.lower() in ("exit", "quit"):
            break
        if query.lower() == "/menu":
            mode = choose_mode()
            continue

        if mode == "auto":
            keys = route(query)
            print("🧭 Selected agents:", ", ".join(AGENTS[k].NAME for k in keys))
        else:
            keys = [mode]
        run_agents(keys, query)

    print("\nGoodbye! 👋")


if __name__ == "__main__":
    main()
