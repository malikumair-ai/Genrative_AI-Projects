# Smart Content Generation Suite

A command-line Generative AI application that brings multiple content creation tools together in one place. Built with Python, LangChain, and Groq, the suite can generate blog posts, compose emails, create social media captions, improve resume bullet points, and analyze images using a vision-capable language model.

> **Project type:** Generative AI · LLM Applications · Prompt Engineering · Multimodal AI  
> **Interface:** Command-line (CLI)  
> **LLM provider:** Groq

---

## Table of Contents

- [Overview](#overview)
- [Features](#features)
- [How It Works](#how-it-works)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Getting Started](#getting-started)
- [Configuration](#configuration)
- [Run the Application](#run-the-application)
- [Available Tools](#available-tools)
- [LangChain Concepts Demonstrated](#langchain-concepts-demonstrated)
- [Example Use Cases](#example-use-cases)
- [Current Scope and Limitations](#current-scope-and-limitations)
- [Security](#security)
- [Future Improvements](#future-improvements)
- [License](#license)

## Overview

Smart Content Generation Suite is a menu-driven application that uses Large Language Models (LLMs) to assist with everyday writing and image-understanding tasks. Each text-generation feature uses a dedicated prompt template and an LCEL chain to send structured instructions to a Groq-hosted model and return a text response.

The image analysis feature sends an image together with a task instruction to a vision model. This allows users to request an image description, text extraction, image analysis, or a social media caption.

The project is organized into separate generator modules, keeping individual AI tasks separate from the shared LLM configuration.

## Features

### 1. Blog Writer

Generate a structured blog post by providing:
- Topic
- Writing tone
- Desired length
- Target keywords

The prompt instructs the model to produce a well-structured, Markdown-formatted blog post with headings and natural keyword integration.

### 2. Email Composer

Generate an email using:
- Sender name
- Recipient name
- Email purpose
- Desired tone
- Key points to include

The prompt requests clear, concise emails and asks the model to follow the selected tone.

### 3. Social Media Caption Generator

Create three caption options based on a content description and preferred vibe. The application includes platform-specific prompt guidance for Instagram, LinkedIn, Twitter/X, and TikTok.

### 4. Resume Bullet Optimizer

Rewrite a user-provided resume bullet for a specified job title and industry. The prompt asks the model to produce three to five achievement-oriented bullet points using action verbs and STAR-style framing.

**Important:** AI-generated metrics must be checked against real experience. Do not present invented achievements or numbers as facts.

### 5. Image-to-Text (Vision)

Provide an image path and select one of four tasks:
- **Describe:** Generate a detailed image description.
- **Extract text:** Extract visible text from the image.
- **Analyze:** Explain visible context and elements.
- **Caption:** Generate a social media caption with emojis and hashtags.

The image is read locally, Base64-encoded, and sent to the vision model as an image URL payload.

## How It Works

### Text-generation workflow

```text
User Input
    |
    v
Feature-specific Generator
    |
    v
ChatPromptTemplate
    |
    v
Groq Chat Model
    |
    v
StrOutputParser
    |
    v
Generated Text
```

The text-generation modules use LangChain Expression Language (LCEL) to compose the prompt, model, and output parser:

```python
chain = prompt | llm | parser
result = chain.invoke(input_data)
```

### Image-analysis workflow

```text
Image Path + Selected Task
          |
          v
 Read Image File
          |
          v
     Base64 Encode
          |
          v
 HumanMessage (Text + Image)
          |
          v
    Groq Vision Model
          |
          v
    Model Response
```

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Application logic and CLI |
| LangChain | Prompt and model orchestration |
| LangChain Core | Chat prompts, messages, and output parsing |
| LangChain Groq | Groq chat-model integration |
| Groq API | Hosted language and vision model inference |
| python-dotenv | Load environment variables from `.env` |
| Pillow | Image-related Python dependency |

## Project Structure

```text
content-suite/
├── generators/
│   ├── __init__.py
│   ├── blog_writer.py
│   ├── email_composer.py
│   ├── image_to_text.py
│   ├── resume_optimizer.py
│   └── social_media.py
├── utils/
│   ├── __init__.py
│   └── llm_setup.py
├── .env.example
├── .gitignore
├── main.py
├── requirements.txt
└── README.md
```

- `main.py` provides the interactive menu and routes user input to the selected generator.
- `generators/` contains the individual content-generation and image-analysis functions.
- `utils/llm_setup.py` centralizes Groq model configuration and API-key loading.
- `.env.example` documents the required environment variable.
- `requirements.txt` lists the Python dependencies.

## Getting Started

### Prerequisites

- Python 3.10 or later
- A Groq API key
- Internet access for API requests
- A terminal or command prompt

### 1. Clone the repository

```bash
git clone https://github.com/devops21131918/content-suite.git
cd content-suite
```

Replace the repository URL with your actual GitHub repository URL if you choose a different repository name or visibility setting.

### 2. Create a virtual environment

**Linux / macOS**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

**Windows (PowerShell)**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root by copying the example file.

**Linux / macOS**

```bash
cp .env.example .env
```

**Windows (PowerShell)**

```powershell
Copy-Item .env.example .env
```

Open `.env` and add your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key
```

The shared LLM configuration also supports optional text-model settings:

```env
GROQ_TEXT_MODEL=openai/gpt-oss-20b
GROQ_VISION_MODEL=qwen/qwen3.8-27b
```

The text model is read from `GROQ_TEXT_MODEL`. The image-analysis module currently selects its vision model directly in `image_to_text.py`; changing `GROQ_VISION_MODEL` in `.env` alone does not currently change that selection. Confirm that the configured model identifiers are available to your Groq account.

## Run the Application

From the project root, run:

```bash
python main.py
```

Choose a tool from the menu and provide the requested information. For image analysis, enter a valid local image path, for example:

```text
test.jpg
```

Use an image file that exists on your machine. The included `test.jpg` can be used when running the application from the project directory.

## Available Tools

| Menu option | Tool | Main inputs |
|---|---|---|
| 1 | Blog Writer | Topic, tone, length, keywords |
| 2 | Email Composer | Sender, recipient, purpose, tone, key points |
| 3 | Social Media Caption | Platform, content description, vibe |
| 4 | Resume Optimizer | Job title, industry, existing bullet |
| 5 | Image to Text | Image path, task selection |
| 0 | Exit | — |

## LangChain Concepts Demonstrated

This project provides practical exposure to the following concepts:

- **ChatPromptTemplate:** Creates reusable system and human message templates.
- **Chat model integration:** Connects LangChain to Groq-hosted models through `ChatGroq`.
- **LCEL:** Composes processing steps with the pipe operator (`|`).
- **StrOutputParser:** Converts model output into a string response for the text-generation chains.
- **Message roles:** Uses system and human messages to structure model instructions.
- **Multimodal messages:** Sends text instructions and image content together through a `HumanMessage`.
- **Model parameters:** Configures model selection, temperature, and maximum output tokens.
- **Environment configuration:** Keeps the API key outside the Python source code using environment variables.

## Example Use Cases

- Draft a blog post outline or first draft for a selected topic.
- Prepare a professional or friendly email from a short brief.
- Generate platform-oriented social media caption ideas.
- Improve the wording of existing resume bullet points while preserving factual accuracy.
- Extract visible text from an image or generate a description of its contents.

## Current Scope and Limitations

This repository is a CLI-based learning project. The current implementation does not include a web interface, user authentication, persistent chat history, a database, RAG, or autonomous agents.

Other implementation details to keep in mind:

- The image payload currently labels image data as `image/jpeg`; use JPEG images unless MIME-type detection is added.
- The social-media platform rules are prompt instructions, not guaranteed platform validation. The LinkedIn rule key should be checked for consistent spelling (`LinkedIn`).
- The menu returns to itself through recursive calls. A loop would be more suitable for long-running interactive use.
- The resume prompt requests bracketed metrics. Verify all generated figures and replace placeholders with truthful, evidence-based results before using them.
- Model availability, rate limits, and API behavior depend on the Groq account and current provider support.

## Security

- Never commit `.env` or expose your Groq API key in source control.
- Keep `.env` in `.gitignore` and share `.env.example` with placeholder values only.
- Do not include real API keys in screenshots, logs, ZIP archives, or public repositories.
- If a real key is accidentally exposed, revoke or rotate it in the provider dashboard.

## Future Improvements

Potential enhancements for future versions:

- Replace recursive menu navigation with a single input loop.
- Add input validation and clearer error handling for API and file errors.
- Detect image MIME types instead of assuming JPEG.
- Correct and validate platform-specific caption rules.
- Add structured output schemas for predictable responses.
- Add automated tests for each generator.
- Add a Streamlit or FastAPI interface.
- Add document question answering with RAG as a separate project or future module.

## License

No license file is currently included. Add a `LICENSE` file before distributing this project as open source. Until then, all rights remain with the copyright holder.

---

**Built as a hands-on Generative AI project to explore LangChain, LCEL, prompt templates, Groq model integration, and multimodal AI.**
