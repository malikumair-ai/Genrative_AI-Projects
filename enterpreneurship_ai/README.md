# 📚 Entrepreneurship AI Assistant

A command-line, multi-agent assistant that answers questions, explains concepts, compares ideas, and builds business roadmaps using the content of five well-known entrepreneurship books. It uses **Retrieval-Augmented Generation (RAG)**: every answer is grounded in passages retrieved from a local vector database, so responses stay connected to the source material.

**Books used**

| Book | Author |
|---|---|
| Zero to One | Peter Thiel |
| The Lean Startup | Eric Ries |
| Rich Dad Poor Dad | Robert T. Kiyosaki |
| The E-Myth Revisited | Michael E. Gerber |
| Blue Ocean Strategy | W. Chan Kim & Renée Mauborgne |

> The book PDFs are **not included** in this repository because they are copyrighted. You must place your own legal copies in the `pdfs/` folder (see [Setup](#-setup)).

---

## ✨ Features

- **6 specialized agents**, each with its own role and personality
- **Auto mode**: an LLM router reads your question and activates one or more suitable agents
- **Manual mode**: pick an agent yourself from a menu
- **Source references**: the search agent lists the book and PDF page of every passage used
- **Multilingual replies**: answers in English, Urdu, or Roman Urdu, matching the language of your question
- **Smart retrieval**: removes copyright pages and links, skips front/back matter for summaries, and detects when you mention a specific book or author
- **Fully local vector store** (ChromaDB) with free, open-source embeddings

---

## 🤖 The Agents

| Agent | File | Role | What it does |
|---|---|---|---|
| Interactive Learning Agent | `agents/agent_learning.py` | Expert tutor | Breaks concepts down with simple language, analogies, examples, and a check question |
| Intelligent Book Search Agent | `agents/agent_search.py` | Strict librarian | Answers **only** from retrieved passages and lists book and page references; says "Not found" otherwise |
| Cross-Book Comparison Agent | `agents/agent_compare.py` | Business strategist | Compares the viewpoints of different authors, with similarities, differences, and when to use each |
| Practical Business Insights Agent | `agents/agent_insights.py` | Startup mentor | Turns theory into real-world scenarios and tests your idea against the books' frameworks |
| Personalized Learning Agent | `agents/agent_personalize.py` | Curriculum designer | Generates summaries, revision notes, MCQs (with sources), and practical exercises |
| AI-Powered Guidance Agent | `agents/agent_guidance.py` | Business consultant | Evaluates your idea and returns an MVP plan, a 30/60/90-day roadmap, metrics, and risks |

---

## 🏗️ Architecture

```mermaid
flowchart LR
    A[PDF books] -->|ingest.py| B[Text chunks]
    B -->|MiniLM embeddings| C[(ChromaDB)]
    U[User query] --> M[main.py]
    M -->|Auto mode| R[LLM router]
    R --> G[Selected agents]
    M -->|Manual mode| G
    G -->|rag_retriever.py| C
    C -->|relevant passages| G
    G -->|prompt + passages| L[Groq LLM]
    L --> O[Answer in terminal]
```

**How it works**

1. `ingest.py` reads the PDFs, splits them into 1000-character chunks (200 overlap), embeds them, and stores them in ChromaDB with the book name and page as metadata.
2. At question time, each agent retrieves the most relevant chunks through `rag_retriever.py`.
3. The chunks and the agent's role prompt are sent to a Groq-hosted LLM, which writes the final answer.

---

## 📁 Project Structure

```
enterpreneurship_ai/
├── agents/
│   ├── __init__.py
│   ├── base.py                # Shared prompt/LLM chain builder
│   ├── agent_learning.py
│   ├── agent_search.py
│   ├── agent_compare.py
│   ├── agent_insights.py
│   ├── agent_personalize.py
│   └── agent_guidance.py
├── pdfs/                      # Your book PDFs (not committed)
├── chroma_db/                 # Generated vector database (not committed)
├── config.py                  # Paths, model names, collection name
├── ingest.py                  # Builds the vector database from the PDFs
├── rag_retriever.py           # Retrieval helpers shared by all agents
├── llm.py                     # Groq LLM factory
├── main.py                    # Interactive CLI (manual + auto mode)
├── list_models.py             # Lists the Groq models available to your key
├── test_agents.py             # Runs sample queries for every agent
├── requirements.txt
├── .env                       # Your API key (not committed)
└── README.md
```

---

## 🛠️ Tech Stack

- **Python 3.12**
- **LangChain** (`langchain-core`, `langchain-groq`, `langchain-chroma`, `langchain-huggingface`, `langchain-text-splitters`, `langchain-community`)
- **ChromaDB** (local vector database)
- **Sentence Transformers** (`sentence-transformers/all-MiniLM-L6-v2`, 384-dimensional embeddings)
- **Groq API** (LLM inference, e.g. `openai/gpt-oss-120b` or `openai/gpt-oss-20b`)
- **PyPDF** (PDF text extraction)

---

## 🚀 Setup

### 1. Clone and create an environment

```bash
git clone <your-repository-url>
cd enterpreneurship_ai

conda create -n ds_env python=3.12 -y
conda activate ds_env
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Add your Groq API key

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key_here
```

You can get a free key from the [Groq Console](https://console.groq.com).

### 4. Choose a model

List the models available to your key:

```bash
python list_models.py
```

Then set the chat model in `config.py`. The name must appear in the list printed above:

```python
GROQ_MODEL = "openai/gpt-oss-120b"
```

### 5. Add the books

Place the five PDFs inside the `pdfs/` folder. File names only need to **contain** these keywords (case-insensitive):

| Keyword in file name | Book |
|---|---|
| `zero to one` | Zero to One |
| `lean startup` | The Lean Startup |
| `rich dad` | Rich Dad Poor Dad |
| `e-myth` | The E-Myth Revisited |
| `blue ocean` | Blue Ocean Strategy |

> Use the **English** edition of every book. The embedding model is English-only, so a translated edition will give poor search results.

### 6. Build the vector database

```bash
python ingest.py
```

This deletes any old `chroma_db/` folder and rebuilds it from scratch. At the end you should see the number of stored embeddings (about 2,900 for the five books).

### 7. Check retrieval

```bash
python rag_retriever.py
```

It runs a test query and prints the first part of the retrieved context.

---

## ▶️ Usage

```bash
python main.py
```

```
Select a mode:
  0. Auto (the system picks the best agents for your query)
  1. Interactive Learning Agent
  2. Intelligent Book Search Agent
  3. Cross-Book Comparison Agent
  4. Practical Business Insights Agent
  5. Personalized Learning Agent
  6. AI-Powered Guidance Agent
  q. Quit
```

- Choose `0` for **auto mode**; the router selects 1 to 3 agents for each question.
- Choose `1`-`6` to talk to a specific agent.
- Type `/menu` at any time to change mode, and `exit` to quit.

### Example queries

| Agent | Example |
|---|---|
| Learning | `Build-Measure-Learn loop kya hota hai? Asaan example ke saath samjhao` |
| Search | `What does Eric Ries say about validated learning?` |
| Compare | `Compare Peter Thiel's monopoly idea with Blue Ocean's uncontested market space` |
| Insights | `My idea is a cloud kitchen in Lahore, test it with the books' frameworks` |
| Personalize | `Make revision notes and MCQs on Blue Ocean Strategy` |
| Guidance | `I want to build an AI study app for university students, what MVP should I build?` |
| Auto | `Compare Zero to One and Blue Ocean, then give me a roadmap for my startup idea` |

### Running a single agent

From the project root:

```bash
python -m agents.agent_search
```

---

## 🧪 Testing

`test_agents.py` runs 5 sample queries per agent plus 5 auto-mode queries and saves the answers to a text file for manual review.

```bash
# Everything (uses many tokens)
python test_agents.py

# Only selected agents
python test_agents.py personalize guidance

# Only the auto router
python test_agents.py auto
```

Results are written to `test_results_<names>.txt`.

---

## ⚙️ Configuration

All settings live in `config.py`:

| Setting | Purpose |
|---|---|
| `GROQ_MODEL` | Groq chat model used by the agents |
| `EMBEDDING_MODEL` | Embedding model (must be the same for ingestion and retrieval) |
| `COLLECTION_NAME` | ChromaDB collection name (shared by `ingest.py` and `rag_retriever.py`) |
| `CHROMA_PERSIST_DIR` | Where the vector database is stored |
| `PDF_DIR` | Folder containing the book PDFs |

If you change `EMBEDDING_MODEL` or `COLLECTION_NAME`, run `python ingest.py` again.

---

## 🩺 Troubleshooting

| Problem | Likely cause and fix |
|---|---|
| `ModuleNotFoundError: langchain.text_splitter` | Use the newer packages: `pip install -U langchain-text-splitters langchain-chroma langchain-huggingface` |
| `ChromaDB is empty` | Run `python ingest.py` first, and make sure `COLLECTION_NAME` is the same everywhere |
| Search returns text in a foreign language | One of the PDFs is a translated edition. Replace it with the English edition and re-run `ingest.py` |
| `429 Rate limit reached` | You hit Groq's token limit for that model. Wait a few minutes, test fewer agents at a time, or switch `GROQ_MODEL` |
| `model_not_found` / `model_decommissioned` | Run `python list_models.py` and pick a model from the list |
| `401 invalid_api_key` | Check `GROQ_API_KEY` in `.env` |
| A PDF is skipped | Make sure its file name contains the keyword from the table in step 5 |

---

## ⚠️ Known Limitations

- References show the **PDF page number**, not the chapter name, because only page metadata is stored.
- There is **no conversation memory**: each question is handled independently.
- Answer quality depends on the chosen LLM and on how well the question matches the book content.
- Free-tier Groq accounts have daily token limits per model.
- Business advice is generated from book principles and is for learning purposes only, not professional financial or legal advice.

---

## 🔮 Future Improvements

- Chapter detection and chapter-level references
- Conversation memory and follow-up questions
- Web or desktop interface
- Support for adding more books
- Automatic diagram generation for frameworks such as the Lean Canvas and the Blue Ocean strategy canvas

---

## 👤 Author

**Malik Umair**
Computer Science student, focused on AI, Data Science, and Software Engineering
GitHub: [Malik21131918-oss](https://github.com/Malik21131918-oss)
