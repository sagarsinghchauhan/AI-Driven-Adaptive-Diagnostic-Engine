# AI-Driven Adaptive Diagnostic Engine

An intelligent quiz platform that adapts question difficulty in real-time based on student performance using **Item Response Theory (IRT)** and generates personalized study plans using **LLM AI agents** (Claude / GPT).

---

## How It Works

```
Student (Browser)
      |
      v
 Streamlit (Frontend UI)
      |
      v  REST API Calls
 FastAPI (Central Hub)  <--- Coordinates everything
   /       \
  v         v
MongoDB    IRT Engine
(Atlas)    (Adaptive Algorithm)
  |              |
  v              v
Prompt Builder ---> LLM Agent (Claude/GPT)
                         |
                         v
                   Study Plan (3-Step Roadmap)
                         |
                         v
                   Displayed in Streamlit
```

### Flow Breakdown

1. **Student** starts a quiz session from the Streamlit UI
2. **FastAPI** creates a session and fetches the first question from **MongoDB**
3. Student answers → **IRT Engine** updates ability score (theta)
   - Correct answer → theta increases → harder questions next
   - Wrong answer → theta decreases → easier questions next
4. Repeat until the student clicks **"Finish Quiz"**
5. FastAPI collects weak topics and sends session data to the **Prompt Builder**
6. **LLM Agent** (Claude or GPT) generates a **personalized 3-step study plan**
7. Study plan is displayed back in the **Streamlit UI**

### Interactive Architecture Diagram

Open [`docs/architecture-flow.html`](docs/architecture-flow.html) in your browser for a live animated flow diagram. Click any node for details.

---

## Tech Stack

| Layer        | Technology                     |
|-------------|--------------------------------|
| Frontend    | Streamlit                      |
| Backend API | FastAPI + Uvicorn              |
| Database    | MongoDB Atlas (Cloud)          |
| Adaptive Algorithm | Item Response Theory (IRT) |
| AI Agent    | LangChain + Anthropic Claude / OpenAI GPT |
| Language    | Python 3.10+                   |

---

## Project Structure

```
AI-Driven-Adaptive-Diagnostic-Engine/
├── app/
│   ├── __init__.py          # FastAPI app setup + startup
│   ├── db/
│   │   └── __init__.py      # MongoDB connection (PyMongo + certifi)
│   ├── models/
│   │   └── schema.py        # Pydantic models (Question, Answer, Session)
│   ├── routes/
│   │   └── session.py       # API endpoints (start, next-question, submit, report)
│   └── services/
│       ├── irt.py           # IRT algorithm (theta update + probability)
│       └── llm.py           # LLM integration (LangChain + Claude/GPT)
├── docs/
│   └── architecture-flow.html  # Interactive architecture diagram
├── frontend.py              # Streamlit UI
├── seed_questions.py        # Seed 25 ML questions into MongoDB
├── requirements.txt         # Python dependencies
├── .env                     # Environment variables (create this)
└── README.md
```

---

## API Endpoints

| Method | Endpoint                     | Description                              |
|--------|------------------------------|------------------------------------------|
| POST   | `/session/start`             | Start a new quiz session                 |
| GET    | `/next-question/{session_id}`| Get the next adaptive question           |
| POST   | `/submit-answer`             | Submit an answer and update ability score|
| GET    | `/session/report/{session_id}`| Generate a personalized study plan (LLM)|

---

## IRT Algorithm (Item Response Theory)

The engine uses a simplified 1-Parameter Logistic (1PL) IRT model:

```
Probability of correct answer:
  P(theta) = 1 / (1 + e^(-(theta - b)))

Ability score update:
  theta_new = theta + eta * (R - P(theta))

Where:
  theta = student's current ability score (starts at 0.0)
  b     = question difficulty (0.1 to 0.9)
  R     = 1 if correct, 0 if wrong
  eta   = learning rate (0.5)
```

- **Correct answer** → theta increases → next question is harder
- **Wrong answer** → theta decreases → next question is easier

---

## Getting Started

### Prerequisites

- Python 3.10 or higher
- MongoDB Atlas account (free tier works)
- Anthropic API key **or** OpenAI API key (for AI study plan generation)

### Step 1: Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/AI-Driven-Adaptive-Diagnostic-Engine.git
cd AI-Driven-Adaptive-Diagnostic-Engine
```

### Step 2: Create Virtual Environment

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
pip install streamlit requests
```

### Step 4: Configure Environment Variables

Create a `.env` file in the project root:

```env
# MongoDB Connection
MONGO_URI=mongodb+srv://YOUR_USERNAME:YOUR_PASSWORD@YOUR_CLUSTER.mongodb.net/?appName=Cluster0
DB_NAME=Question-Bank

# LLM Provider - choose "anthropic" or "openai"
LLM_PROVIDER=anthropic

# Add YOUR API key here (required for AI-generated study plans)
ANTHROPIC_API_KEY=sk-ant-xxxxxxxxxxxxxxxxxxxxx

# OR if using OpenAI:
# LLM_PROVIDER=openai
# OPENAI_API_KEY=sk-xxxxxxxxxxxxxxxxxxxxx
```

> **Important:** You must add your own Anthropic or OpenAI API key. Without it, the AI study plan generation will not work. Get your key from:
> - Anthropic: https://console.anthropic.com/
> - OpenAI: https://platform.openai.com/api-keys

### Step 5: Set Up MongoDB Atlas

1. Go to [MongoDB Atlas](https://cloud.mongodb.com/) and create a free cluster
2. Go to **Network Access** → Add your IP address (or `0.0.0.0/0` for development)
3. Go to **Database Access** → Create a database user
4. Copy the connection string and paste it in your `.env` file as `MONGO_URI`

### Step 6: Seed the Database

```bash
python seed_questions.py
```

This inserts 25 Machine Learning questions into MongoDB with varying difficulty levels (0.1 to 0.9).

### Step 7: Start the Backend Server

```bash
uvicorn app:app --host 127.0.0.1 --port 8000
```

You should see:
```
database connected successfully
Uvicorn running on http://127.0.0.1:8000
```

API docs available at: http://127.0.0.1:8000/docs

### Step 8: Start the Frontend (New Terminal)

Open a **new terminal**, activate the virtual environment, and run:

```bash
streamlit run frontend.py
```

This opens the app in your browser at http://localhost:8501

---

## Usage

1. Click **"Start Quiz"** to begin a new adaptive session
2. Answer Machine Learning questions — difficulty adjusts automatically
3. Watch your **ability score** update in real-time
4. Click **"Finish Quiz"** when ready
5. The **AI agent** analyzes your performance and generates a **personalized 3-step study plan**:
   - **Step 1:** Focus area (your weakest topic)
   - **Step 2:** Recommended resources
   - **Step 3:** Practice strategy

---

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
