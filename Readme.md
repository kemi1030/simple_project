
```markdown
# 🚀 Smart Grafana Assistant — Project Documentation

A smart AI assistant that:
- Reads and understands Grafana alert logs.
- Uses RAG (Retrieval-Augmented Generation) to answer questions grounded in real log data.
- Runs real-time checks and remediation actions through an MCP (Managed Control Plane) server.
- Exposes a chatbot interface for DevOps/SRE teams.

---

## 📌 **Project Overview**

```

graph TD
A\[User Question] --> B\[LangChain Agent]
B --> C\[Vector DB Retriever (Logs)]
B --> D\[LLM (GPT-4 or Local)]
D --> B
B --> E\[MCP Server (Tools API)]
E --> F\[Infra / Prometheus / Scripts]

```

---

## ✅ **Main Components**

| Component | Description |
|-----------|--------------|
| **Grafana + Loki** | Stores and queries real-time logs. |
| **Vector DB** | Stores log embeddings (Chroma, Pinecone, Weaviate). |
| **Embeddings** | OpenAI Embeddings or Hugging Face sentence-transformers. |
| **LLM** | OpenAI GPT-4 or local Ollama Llama-3 for generation. |
| **LangChain** | Orchestrates RAG flow, Retriever, Tools, Agents. |
| **MCP Server** | FastAPI backend exposing real-time check APIs. |
| **Frontend** | Streamlit UI, Slack bot, or API interface for users. |

---

## ⚙️ **How It Works**

1. **Logs Ingested:** Loki collects logs from servers.
2. **Logs Embedded:** Chunks of logs are embedded and stored in a Vector DB.
3. **Question Asked:** User asks a question via chatbot.
4. **Retriever:** LangChain searches the Vector DB for relevant log chunks.
5. **LLM Generates:** The LLM uses retrieved chunks to generate a grounded answer.
6. **Agent + Tools:** If action needed (e.g., real-time check), the LLM calls MCP APIs as Tools.
7. **Response:** The user gets a smart answer and real-time context.

---

## 🗂️ **Folder Structure**

```

/smart-assistant/
├── /backend/           # FastAPI MCP server
├── /frontend/          # Streamlit or Slack bot
├── /langchain\_app/     # Retriever, Agent, LLM config
├── /vector\_db/         # Embedding scripts, DB setup
├── /docs/              # Project documentation
└── README.md

```

---

## ✅ **MCP Server**

### 📌 **Purpose**
Handles real-time checks, automation, and secure system actions triggered by the LangChain Agent.

### 📌 **Sample Endpoints**

| Method | Path | Description |
|--------|------|--------------|
| `GET` | `/check_cpu?server=prod-01` | Returns current CPU usage. |
| `POST` | `/restart_service` | Restarts a given service on a node. |
| `GET` | `/query_prometheus?query=` | Runs PromQL and returns result. |

**Auth:**  
Use API keys or basic auth. Rotate keys regularly!

---

## ✅ **Grafana Setup**

- **Alert Rules:** Create LogQL-based alerts in Grafana using Loki.
- **Contact Point:** Add MCP server webhook URL.
- **Example Alert Rule:**  
```

count\_over\_time({app="myapp", level="error"}\[5m]) > 10

````

---

## ✅ **Vector DB Setup**

1. Chunk logs (daily, hourly, or by meaningful block).
2. Generate embeddings using `sentence-transformers` or OpenAI embeddings.
3. Store vectors in Chroma/Pinecone.
4. Expose Retriever in LangChain config.

---

## ✅ **LLM Config**

- Default: OpenAI GPT-4 `gpt-4o` or `gpt-3.5-turbo`.
- Local: Use Ollama with `Llama 3` or `Mistral`.
- Set keys as environment variables: `OPENAI_API_KEY`, `OLLAMA_API_KEY`.

---

## ✅ **LangChain Orchestration**

- Define Retriever → queries Vector DB.
- Define Tools → wraps MCP server endpoints.
- Define Agent → LLM decides to call Tools if needed.
- Use Memory if you want conversational context.

---

## ✅ **Frontend**

- Start with Streamlit for easy local chat UI.
- Later integrate with Slack, Discord, or MS Teams.
- Or expose as an API to plug into your CI/CD.

---

## ✅ **Security Notes**

- Protect MCP endpoints with API keys.
- Use HTTPS for webhooks and APIs.
- Store LLM keys and vector DB creds in `.env` or Vault.
- Limit what actions Tools can do. E.g., don’t let “restart all servers” run unchecked.

---

## ✅ **How to Run**

```bash
# 1. Start MCP Server
uvicorn backend.main:app --reload

# 2. Index logs (one time or periodic)
python vector_db/embed_logs.py

# 3. Start LangChain Agent + Frontend
streamlit run frontend/app.py
````

---

## ✅ **Useful Commands**

* **Add new Tool:** Define FastAPI endpoint → add LangChain Tool.
* **Update embeddings:** Re-chunk logs → re-embed → upsert to Vector DB.
* **Test alerts:** Fire a fake alert from Grafana → verify webhook.

---

## ✅ **TODO**

* [ ] Add auth & logging.
* [ ] Write unit tests for MCP Tools.
* [ ] Expand vector DB schema.
* [ ] Add example notebooks for embeddings.
* [ ] Document onboarding steps for new team members.

---

## ✅ **Contact**

Project Maintainer: *You!*
Questions? Open an issue or contribute!

---

**Happy hacking 🚀**

```

---
