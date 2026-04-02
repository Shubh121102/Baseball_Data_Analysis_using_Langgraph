# ⚾ AI-Powered World Series Data Analyst (LangGraph + Pandas)

An intelligent, agentic AI system that analyzes baseball data using natural language. This project leverages **LangGraph**, **LangChain Pandas Agents**, and **Pandas** to build a multi-step workflow that routes user queries to the correct dataset and generates meaningful insights in real time.

---

## 🚀 Overview

This project demonstrates how to build an **AI-powered baseball data assistant** capable of:

* Understanding natural language queries
* Routing them to the correct dataset (World Series, playoffs, regular season, team, batting, pitching)
* Executing data analysis using Pandas
* Returning clear, human-readable insights

It introduces the concept of **agentic workflows**, where multiple components collaborate to solve a task intelligently.

---

## 🧠 Key Features

* 🔀 **Smart Query Routing**
  Automatically maps user questions to the appropriate dataset

* 🤖 **Agentic Workflow (LangGraph)**
  Implements a structured **route → query pipeline**

* 📊 **Pandas Data Analysis via LLMs**
  Uses a ReAct-style Pandas agent for reasoning over structured data

* 🔁 **Robust Query Handling**
  Includes retries, schema previews, and error handling

* 📁 **Multi-Dataset Support**
  Works across:

  * World Series stats
  * Playoffs data
  * Regular season data
  * Team statistics
  * Player batting stats
  * Pitching stats

---

## 🏗️ Architecture

```text
User Query (Natural Language)
        ↓
Routing Node (Dataset Selection)
        ↓
Query Node (Pandas Agent)
        ↓
Final Answer (Human-readable insight)
```

---

## 📚 What You'll Learn

* Fundamentals of **LangGraph** for building multi-step AI workflows
* How to design **agent-based systems** for structured data reasoning
* Converting natural language → **Pandas operations**
* Building and managing **Pandas DataFrame agents**
* Implementing **state management and error handling**

---

## 🛠️ Tech Stack

* Python
* LangGraph
* LangChain
* Pandas
* Jupyter Notebook

---

## 📦 Setup Instructions

### 1. Clone the repository

```bash
git clone https://github.com/your-username/your-repo-name.git
cd your-repo-name
```

### 2. Create virtual environment

```bash
python -m venv myenv
source myenv/bin/activate  # On Windows: myenv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Add environment variables

Create a `.env` file and add your API keys:

```env
OPENAI_API_KEY=your_api_key_here
```

### 5. Run the project

```bash
To run the project, command -  py -m src.graph in the terminal 
```

---

## 🎯 Use Cases

* Sports analytics dashboards
* AI-powered data assistants
* Financial or business data analysis tools
* Any application requiring structured data reasoning

---

## 👨‍💻 Who This Is For

* Beginners to intermediate Python developers
* Aspiring Data Scientists / AI Engineers
* Anyone interested in **LLMs + data analysis + agent systems**

---

## ✨ Key Takeaway

This project goes beyond simple prompt engineering and teaches you how to build **intelligent, multi-step AI systems that reason over data** — a crucial skill for modern AI applications.

---

## 📌 Future Improvements

* Add visualization dashboards (e.g., Streamlit)
* Expand dataset coverage
* Improve routing with embeddings instead of keywords
* Deploy as a web API using FastAPI

---

## 📝 License

This project is open-source and available under the MIT License.


