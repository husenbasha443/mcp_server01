[![MseeP.ai Security Assessment Badge](https://mseep.net/pr/husenbasha443-mcp-server01-badge.png)](https://mseep.ai/app/husenbasha443-mcp-server01)

# 🤖 MCP Agentic AI (MCP v1.25 + Streamlit)

This project demonstrates a **Model Context Protocol (MCP)** based **Agentic AI system** using:

* **MCP v1.25.0 (Anthropic SDK)**
* **Custom MCP tools** (Arxiv, Wikipedia, Math)
* **LLM (Groq – LLaMA 3.1)**
* **Streamlit frontend**
* **SSE-based MCP client-server architecture**

---

## 📁 Project Structure

```
mcp-agentic-ai/
│
├── client/
│   ├── __init__.py
│   ├── agent.py          # MCP client (SSE-based)
│   └── llm.py            # LLM configuration
│
├── frontend/
│   ├── __init__.py
│   └── app.py            # Streamlit UI
│
├── server/
│   ├── __init__.py
│   ├── mcp_server.py     # MCP server (SSE ASGI app)
│   └── tools/
│       ├── __init__.py
│       ├── arxiv_tool.py
│       ├── math_tool.py
│       └── wiki_tool.py
│
├── main.py               # CLI test runner
├── .env                  # Environment variables
├── requirements.txt
└── README.md
```

---

## ⚙️ Requirements

* Python **3.10+** (tested on Python 3.12)
* Virtual environment recommended
* Groq API Key

---

## 📦 Install Dependencies

```bash
python -m venv .venv
.venv\Scripts\activate        # Windows
# source .venv/bin/activate   # Linux / Mac

pip install -r requirements.txt
```

---

## 🔐 Environment Setup

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key_here
```

---

## 🚀 How to Run the Project

### 1️⃣ Start the MCP Server (REQUIRED)

> MCP v1.25 uses **SSE**, so the server **must be run with Uvicorn**

From **project root**:

```bash
uvicorn server.mcp_server:app --host 127.0.0.1 --port 3333
```

You should see:

```
Uvicorn running on http://127.0.0.1:3333
```

This exposes:

* `/sse`
* `/tools`

---

### 2️⃣ Start the Streamlit Frontend

Open a **new terminal** (keep MCP server running):

```bash
streamlit run frontend/app.py
```

Then open in browser:

```
http://localhost:8501
```

---

## 🧪 Example Query

```
Find research on LLM agents,
explain simply,
and calculate (5 * 6) + 10
```

---

## 🧠 How It Works (High-Level)

1. **Streamlit UI** sends user question
2. **MCP client (SSE)** connects to MCP server
3. Client fetches available tools
4. LLM receives:

   * System prompt
   * Available MCP tools
   * User question
5. LLM generates response using tool context

---

## 🛠 Available MCP Tools

| Tool               | Description            |
| ------------------ | ---------------------- |
| `search_arxiv`     | Fetch research papers  |
| `search_wikipedia` | Get topic explanations |
| `add`, `multiply`  | Math calculations      |

---



## 👤 Author

**Husen Basha**
Agentic AI & MCP Learning Project

---

