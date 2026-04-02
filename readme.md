# 🤖 AgentX AI – Multi-LLM Intelligent Chatbot

AgentX AI is a full-stack AI chatbot that integrates multiple Large Language Models (LLMs) such as Groq (LLaMA3, Mixtral) and OpenAI (GPT-4o-mini) using LangChain and LangGraph. It enables intelligent agent workflows with tool integration like real-time web search and provides an interactive UI using Streamlit.

---

## 🚀 Features

- 🔥 Multi-LLM Support (Groq + OpenAI)
- 🔄 Dynamic Model Switching (choose between multiple models at runtime)
- 🧠 Intelligent Agent (ReAct Architecture via LangGraph)
- 🌐 Web Search Integration (Tavily API)
- ⚡ High-performance FastAPI backend
- 🎨 Interactive UI using Streamlit
- 🧩 Modular and scalable architecture

---

## 🤖 Supported Models

### Groq Models
- `llama-3.3-70b-versatile` → High-quality reasoning and complex tasks
- `mixtral-8x7b-32768` → Faster responses with efficient performance

### OpenAI Models
- `gpt-4o-mini` → Lightweight and cost-effective model

---

## 🏗️ Tech Stack

| Layer        | Technology Used |
|-------------|----------------|
| Frontend    | Streamlit      |
| Backend     | FastAPI        |
| AI Framework| LangChain, LangGraph |
| LLMs        | Groq (LLaMA 3.3, Mixtral), OpenAI |
| Tools       | Tavily Search API |
| Environment | Pipenv / Python |

---

## 📂 Project Structure
aiagentchatbot/
│
├── app.py # AI agent logic (LangGraph)
├── backend.py # FastAPI backend
├── frontend.py # Streamlit UI
├── Pipfile # Dependencies
└── .env # API Keys


---

## ⚙️ Installation & Setup
### Install Dependencies
pipenv install
  
## .ENV
GROQ_API_KEY=your_groq_api_key
OPENAI_API_KEY=your_openai_api_key
TAVILY_API_KEY=your_tavily_api_key

## Run Backend Server
pipenv run uvicorn backend:app--reload--port 9999


## Run Frontend
pipenv run streamlit run frontend.py


