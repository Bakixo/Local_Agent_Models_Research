# Local LLM Agents Playground

This repository contains experimental implementations of **agent-based systems**
running on **local Large Language Models (LLMs)** using **LM Studio** and **Ollama**.

The project focuses on **tool-using agents**, **agent routing**, and **framework comparison**
to understand how different agent architectures behave in real scenarios.

---

## 🚀 Project Goals

- Experiment with **local LLMs** instead of cloud-based APIs
- Build **tool-enabled agents** (HTTP requests, file writing)
- Compare different **agent frameworks**
- Implement **agent routing** based on user intent
- Explore practical agent use cases (web search, automation, psychology agents)

---

## 🧠 Implemented Agents

### 1️⃣ SmolAgents – Code Agent
- Uses `smolagents` + `litellm`
- Runs on LM Studio (local server)
- Can:
  - Fetch web content
  - Write responses to files
  - Execute multi-step tool-based reasoning

### 2️⃣ Phi – Web Search Agent
- Built with `phi`
- Uses Ollama backend
- Integrates DuckDuckGo search
- Always returns answers with sources

### 3️⃣ Psychology Agent Router
- Custom HTTP-based chatbot
- Routes user input to different agents:
  - **empati** → empathetic responses
  - **bilgi** → informational responses
  - **kriz** → crisis-oriented responses
- Demonstrates **intent-based agent selection**

---

## 📁 Project Structure

local-llm-agents-playground
│
├── agents/
│ ├── smolagents_code_agent.py
│ ├── phi_web_agent.py
│ └── psychology_agent_router.py
│
├── tools/
│ └── reusable tool functions
│
├── experiments/
│ └── local LLM API tests
│
├── requirements.txt
├── README.md
└── .gitignore



---

## ⚙️ Requirements

- Python 3.9+
- Local LLM runtime:
  - **LM Studio** (OpenAI-compatible API)
  - **Ollama**

Install dependencies:
```bash
pip install -r requirements.txt
```


▶️ How to Run
SmolAgents Code Agent
python agents/smolagents_code_agent.py

Phi Web Agent
python agents/phi_web_agent.py

Psychology Agent Router
python agents/psychology_agent_router.py
