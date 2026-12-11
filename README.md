# 🤖 AI Customer Support Chatbot — LangChain Prompt Engineering

A hands-on project exploring **prompt engineering with LangChain** and the **Groq LLM**, from basic static prompts to a context-aware chatbot that remembers conversation history.

---

## 📌 What This Project Covers

| Concept | Description |
|---|---|
| **Static Prompting** | Fixed prompts sent directly to the LLM, built with a Streamlit UI |
| **Dynamic Prompting** | Reusable prompt templates with variables filled at runtime, built with a Streamlit UI |
| **Messages** | Structuring conversations with `SystemMessage`, `HumanMessage`, and `AIMessage` |
| **Chatbot** | An interactive chatbot that keeps track of the conversation |
| **MessagesPlaceholder** | Injecting stored chat history into a `ChatPromptTemplate` for context-aware replies |

---

## 🛠️ Tech Stack

- **Python 3.9**
- **LangChain** (prompt templates, chat messages)
- **Groq** (LLM provider)
- **Streamlit** (web interface)
- **python-dotenv** (API key management)

---

## 📂 Project Structure

```
├── basic.py                 # Basic LLM call
├── Prompt.py                # Prompting with Streamlit
├── Prompts.py               # Prompting with Streamlit
├── chatbot.py               # Interactive chatbot
├── messages.py              # System / Human / AI messages
├── message_placeholder.py   # Chat history with MessagesPlaceholder
├── chat_history.txt         # Sample conversation history
├── requirements.txt         # Dependencies
└── .gitignore
```

---

## ⚙️ Setup & Installation

**1. Clone the repository**
```bash
git clone https://github.com/Gyaneshwar116/AI_Customer_Support_Chatbot.git
cd AI_Customer_Support_Chatbot
```

**2. Create and activate a virtual environment**
```bash
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # Mac/Linux
```

**3. Install dependencies**
```bash
pip install -r requirements.txt
```

**4. Add your Groq API key**

Create a `.env` file in the project root:
```
GROQ_API_KEY=your_api_key_here
```

---

## ▶️ How to Run

**Streamlit apps:**
```bash
streamlit run Prompt.py
```

**Python scripts:**
```bash
python chatbot.py
python message_placeholder.py
```

---

## 💡 Key Learnings

- Difference between **static** and **dynamic** prompts and when to use each
- How chat models use **message roles** (system, human, AI) to shape responses
- How **MessagesPlaceholder** lets a prompt carry previous conversation for context
- Keeping API keys secure with `.env` and `.gitignore`

---

## 👤 Author

**Gyaneshwar Babbili**
GitHub: [@Gyaneshwar116](https://github.com/Gyaneshwar116)
