import sys
import time
from main import AGENTS, route

# 5 test queries per agent (mixed English and Roman Urdu)
TESTS = {
    "learning": [
        "Explain MVP in simple words",
        "Build-Measure-Learn loop kya hota hai? Asaan example ke saath samjhao",
        "What is a monopoly in Zero to One, explain like I am a beginner",
        "Assets aur liabilities mein kya farq hai?",
        "What does the E-Myth mean by working ON your business?",
    ],
    "search": [
        "What is a Blue Ocean and a Red Ocean?",
        "What does Eric Ries say about validated learning?",
        "Rich Dad Poor Dad mein rich dad ne paisay ke bare mein kya sikhaya?",
        "What are the secrets mentioned in Zero to One?",
        "Who won the 2022 FIFA World Cup?",
    ],
    "compare": [
        "Compare Peter Thiel's monopoly idea with Blue Ocean's uncontested market space",
        "Lean Startup aur E-Myth ka business start karne ka approach compare karo",
        "How do Rich Dad Poor Dad and The E-Myth Revisited differ on entrepreneurship?",
        "Compare how each book thinks about competition",
        "Which books talk about innovation and how do their views differ?",
    ],
    "insights": [
        "I want to start an online tutoring app for school kids in Pakistan",
        "My idea is a cloud kitchen in Lahore, test it with the books' frameworks",
        "Mera apna clothing brand shuru karne ka idea hai, kahan se start karun?",
        "How can a small bakery use systems thinking?",
        "I have a mobile app idea but no money, what should I do first?",
    ],
    "personalize": [
        "Make revision notes and MCQs on Blue Ocean Strategy",
        "Give me a summary of The Lean Startup",
        "Zero to One ke liye 5 MCQs banao",
        "Give me practical exercises on Rich Dad Poor Dad's cash flow ideas",
        "Create revision notes for The E-Myth Revisited",
    ],
    "guidance": [
        "I want to open a small cloud kitchen in Lahore, give me a roadmap",
        "Mujhe freelancing se apni AI agency banani hai, roadmap do",
        "Evaluate my idea: a subscription box for healthy snacks",
        "I have 5 lakh rupees, how should I use it to start a business?",
        "I want to build an AI study app for university students, what MVP should I build?",
    ],
}

# 5 mixed queries to test the auto router
AUTO_TESTS = [
    "Explain MVP and also show where the book mentions it",
    "Compare Zero to One and Blue Ocean, then give me a roadmap for my startup idea",
    "Lean Startup pe MCQs banao aur concepts asaan karke samjhao",
    "I want to start a food delivery startup, what do the books say and what should I do?",
    "What is the difference between assets and liabilities?",
]


def main() -> None:
    # Usage: python test_agents.py [agent names or "auto"]; no arguments runs everything
    wanted = sys.argv[1:] or list(TESTS.keys()) + ["auto"]
    results = []

    for key, queries in TESTS.items():
        if key not in wanted:
            continue
        agent = AGENTS[key]
        for q in queries:
            print(f"Testing [{key}] {q}")
            try:
                answer = agent.run(q)
            except Exception as e:
                answer = f"❌ ERROR: {e}"
            results.append(f"\n{'=' * 70}\n[{agent.NAME}] {q}\n{'=' * 70}\n{answer}\n")
            time.sleep(2)

    if "auto" in wanted:
        for q in AUTO_TESTS:
            keys = route(q)
            print(f"Testing [auto -> {keys}] {q}")
            results.append(f"\n{'#' * 70}\n[AUTO] {q}\nRouted to: {keys}\n{'#' * 70}\n")
            for key in keys:
                try:
                    answer = AGENTS[key].run(q)
                except Exception as e:
                    answer = f"❌ ERROR: {e}"
                results.append(f"--- {AGENTS[key].NAME} ---\n{answer}\n")
                time.sleep(2)

    out = "test_results_" + "_".join(wanted) + ".txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write("\n".join(results))
    print(f"\n✅ Done. Results saved in {out}")


if __name__ == "__main__":
    main()
