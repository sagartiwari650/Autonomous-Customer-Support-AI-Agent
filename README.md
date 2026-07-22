# 🤖 Autonomous AI Customer Support Agent

An AI-powered customer support system that automates customer interactions, understands uploaded images, retrieves knowledge using Retrieval-Augmented Generation (RAG), and intelligently routes support tickets for automatic approval or human review.

---

## 🚀 Features

### 💬 AI Customer Support
- Natural language conversation
- Multi-turn conversation memory
- PostgreSQL-based chat history

### 🖼️ Vision AI
- Image upload support
- Automatic image analysis using Qwen2.5-VL
- Detects visible product issues
- Uses image context during ticket creation

### 🧠 Intelligent Intake Agent
- Collects customer information
- Validates:
  - Customer Name
  - Email Address
  - Issue Description
- Uses both conversation and image analysis
- Asks only one follow-up question when information is missing

### 📚 RAG Knowledge Base
- FAISS Vector Database
- Semantic Search
- Context-aware responses
- Product documentation retrieval

### 🎯 Issue Classification
Automatically classifies customer issues into categories such as:
- Refund
- Return
- Warranty
- Technical Support
- Shipping
- Billing
- General Inquiry

### 🤖 Supervisor Agent
Determines:
- Ticket Priority
- Auto Approval
- Human Review Required

### 🎫 Ticket Management
- Automatic ticket creation
- PostgreSQL storage
- Ticket status tracking
- Manager review workflow

### 👨‍💼 Manager Dashboard
- Pending tickets
- Approve/Reject tickets
- Ticket history
- Customer information

---

# 🏗️ System Architecture

```
Customer
     │
     ▼
Upload Image (Optional)
     │
     ▼
Vision Analysis
     │
     ▼
Conversation Memory
(PostgreSQL)
     │
     ▼
AI Intake Agent
     │
     ▼
Issue Classification
     │
     ▼
RAG Retrieval
     │
     ▼
AI Response
     │
     ▼
Supervisor Agent
     │
 ┌───────────────┐
 │               │
 ▼               ▼
Auto Approve   Manager Review
 │               │
 ▼               ▼
 Ticket Closed  Human Approval
```

---

# 🛠️ Tech Stack

## Backend

- FastAPI
- Python

## AI

- LangChain
- LangGraph
- Groq LLM
- OpenRouter
- Qwen2.5-VL
- FAISS

## Database

- PostgreSQL

## Frontend

- Streamlit

## Other Libraries

- Pydantic
- SQLAlchemy
- Pillow
- Requests

---

# 📂 Project Structure

```
Autonomous-Customer-Support-AI-Agent/
│
├── app/
│   ├── agents/
│   ├── api/
│   ├── database/
│   ├── memory/
│   ├── models/
│   ├── rag/
│   ├── services/
│   ├── vision/
│   ├── workflow/
│   └── utils/
│
├── uploads/
├── requirements.txt
├── docker-compose.yml
├── README.md
└── .env.example
```

---

# ⚙️ Installation

## Clone Repository

```bash
git clone https://github.com/yourusername/Autonomous-Customer-Support-AI-Agent.git

cd Autonomous-Customer-Support-AI-Agent
```

---

## Create Virtual Environment

```bash
python -m venv venv
```

Windows

```bash
venv\Scripts\activate
```

Linux / Mac

```bash
source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Configure Environment Variables

Create a `.env` file.

Example:

```env
GROQ_API_KEY=your_groq_api_key

OPENROUTER_API_KEY=your_openrouter_api_key

DATABASE_URL=postgresql://username:password@localhost:5432/customer_support

HF_TOKEN=your_huggingface_token
```

---

## Run Backend

```bash
uvicorn app.api.main:app --reload
```

---

## Run Streamlit

```bash
streamlit run streamlit_app.py
```

---

# 📸 Example Workflow

### Customer uploads image

```
📷 Broken Canon Camera
```

Customer says

```
That is the problem.
```

The Vision Model detects

```
Broken camera lens
```

The Intake Agent combines:

- Conversation
- Image Analysis

and automatically creates a support ticket without asking the customer to describe the visible issue again.

---

# 📈 Future Improvements

- Email notifications
- Authentication & Authorization
- Docker deployment
- Kubernetes support
- Multi-language support
- Voice customer support
- Analytics dashboard
- Customer sentiment analysis

---

# 📄 License

This project is licensed under the MIT License.

---

# 👨‍💻 Author

**Sagar Tiwari**

M.Sc. Computer Applications  
National Institute of Technology Tiruchirappalli (NIT Trichy)

LinkedIn: https://www.linkedin.com/in/sagar-tiwari-323273301

GitHub: https://github.com/sagartiwari650

---

# ⭐ If you like this project

Please consider giving it a ⭐ on GitHub!