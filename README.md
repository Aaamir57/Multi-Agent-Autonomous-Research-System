# 🤖 Multi-Agent Autonomous Research System

An AI-powered research assistant built with **LangChain**, **OpenAI**, **Tavily**, and **Streamlit**. Given any topic, a team of specialized AI agents collaborates to search the web, read source pages, draft a factual report, critique it, and revise it into a polished final document.

---

## ✨ Key Features

- **Autonomous 5-Step Pipeline**: Separates searching, reading, writing, reviewing, and revising into dedicated steps.
- **Live Web Search & Scraping**: Uses Tavily for web search and BeautifulSoup for extracting clean text from web pages.
- **Self-Critique & Revision Loop**: A Critic evaluates the first draft and provides a score and actionable feedback, which a Reviser uses to improve the final output.
- **Interactive Web UI**: Built with Streamlit, featuring live status updates, tabbed views (**Final Report**, **Critic Feedback**, **Raw Research**), and a one-click `.txt` report download.
- **CLI Support**: Can also be run directly from the terminal without the web interface.

---

## 🔄 How It Works

```mermaid
flowchart LR
    A[Topic Input] --> B[1. Search Agent<br/>Tavily Web Search]
    B --> C[2. Reader Agent<br/>URL Scraping]
    C --> D[3. Writer Chain<br/>Initial Draft]
    D --> E[4. Critic Chain<br/>Review & Score]
    E --> F[5. Reviser Chain<br/>Final Report]
```

1. **Search Agent (`build_search_agent`)**: Uses the `web_search` tool (Tavily) to locate reliable URLs, profiles, stats, and snippets for the topic.
2. **Reader Agent (`build_reader_agent`)**: Uses the `scrape_url` tool (Requests + BeautifulSoup) to extract clean, detailed text from the best source URL.
3. **Writer (`writer_chain`)**: Synthesizes the search metadata and scraped content into a structured draft with headings (`Overview`, `Profile`, `Statistics/Rankings`, `Key Milestones`, `Career Impact`, `References`) and in-text citations.
4. **Critic (`critic_chain`)**: Reviews the initial draft and outputs an overall score out of 10, key strengths, areas for improvement, and actionable recommendations.
5. **Reviser (`reviser_chain`)**: Rewrites and refines the draft by addressing the Critic's feedback against the original research context.

---

## 📁 Project Structure

| File | Description |
| :--- | :--- |
| `app.py` | Streamlit web application providing the UI, progress status, tabbed results, and report download. |
| `pipeline.py` | Orchestrates the 5-step multi-agent workflow (`run_research_pipeline`) and provides a CLI entry point. |
| `agents.py` | Configures the LLM (`gpt-5.4-mini`), ReAct agents (`build_search_agent`, `build_reader_agent`), and prompt chains (`writer_chain`, `critic_chain`, `reviser_chain`). |
| `tools.py` | Defines the `@tool` functions `web_search` (Tavily) and `scrape_url` (Requests + BeautifulSoup). |
| `requirements.txt` | Python package dependencies for the agent pipeline. |

---

## 🛠️ Tech Stack

- **LLM & Orchestration**: LangChain (`langchain`, `langchain-openai`, `langchain-core`, `langchain-community`)
- **Search API**: Tavily (`tavily-python`)
- **Web Scraping**: `requests`, `beautifulsoup4`
- **Web Interface**: Streamlit (`streamlit`)
- **Configuration**: `python-dotenv`, `pydantic`

---

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/Aaamir57/Multi-Agent-Autonomous-Research-System.git
cd Multi-Agent-Autonomous-Research-System
```

### 2. Create and Activate a Virtual Environment

**Windows (PowerShell):**
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
pip install streamlit
```

> **Note:** `app.py` uses `streamlit`, which is installed separately if not listed in `requirements.txt`.

### 4. Set Up Environment Variables

Create a `.env` file in the root directory of the project and add your API keys:

```env
OPENAI_API_KEY=your_openai_api_key_here
TAVILY_API_KEY=your_tavily_api_key_here

# Optional: set a custom OpenAI-compatible base URL if needed
# OPENAI_BASE_URL=https://your-custom-endpoint/v1
```

---

## ▶️ Usage

### Option 1: Run the Streamlit Web App (Recommended)

```bash
streamlit run app.py
```

1. Open the local URL shown in your terminal (typically `http://localhost:8501`).
2. Enter a research topic (e.g., `Quantum Computing Trends 2026`).
3. Click **Start Research**.
4. View the **Final Report**, **Critic Feedback**, and **Raw Research** tabs, or download the report as a `.txt` file.

### Option 2: Run from the Command Line

```bash
python pipeline.py
```

Enter a research topic when prompted, and the pipeline will print step-by-step logs along with the final report and critic feedback directly in the terminal.
