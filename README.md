# AI-Powered Customer Support Automation System using LangGraph

## Overview

This project implements an **AI-Powered Customer Support Automation System** for **ABC Technologies**, a SaaS company providing cloud-based business management software.

The system automates customer support by classifying customer queries, routing them to the correct department, retrieving relevant information from company documents using Retrieval-Augmented Generation (RAG), storing conversation history in SQLite memory, supporting Human-in-the-Loop approval for high-risk requests, and generating professional customer responses.

The project has been developed using **LangGraph**, **LangChain**, **FAISS**, **SQLite**, **HuggingFace Embeddings**, and **Ollama (Qwen2.5:3b)**.

---

# Features

The system performs the following tasks:

* Accept customer support queries.
* Classify customer intent automatically.
* Route requests to the correct support department.
* Retrieve relevant information from company documents using RAG.
* Store customer conversations using SQLite memory.
* Recall previous customer issues.
* Escalate high-risk requests for Human-in-the-Loop approval.
* Generate professional responses through a Supervisor Agent.
* Provide an interactive AI chatbot using a local LLM (Ollama + Qwen2.5:3b).

---

# Support Departments

| Department        | Handles                                                        |
| ----------------- | -------------------------------------------------------------- |
| Sales             | Product information, subscription plans, pricing               |
| Technical Support | Installation, login issues, application crashes, configuration |
| Billing           | Payments, invoices, refunds                                    |
| Account           | Password reset, account updates, activation/deactivation       |

---

# Human Approval Required

The following requests require supervisor approval:

* Refund Requests
* Subscription Cancellation
* Account Closure
* Compensation Requests
* Escalation to Management

---

# Technologies Used

* Python
* LangGraph
* LangChain
* Ollama
* Qwen2.5:3b
* FAISS Vector Store
* HuggingFace Sentence Transformers
* SQLite
* TypedDict State Management

---

# Project Structure

```text
Customer_Support/

agents.py
approval.py
app.py
graph.py
interactive_app.py
memory.py
memory.db
rag.py
state.py
supervisor.py

README.md
requirements.txt
workflow.png
screenshots.pdf


docs/
│── company_policy.txt
│── pricing_guide.txt
│── technical_manual.txt
│── faq.txt


tests/
│── __init__.py
│── test_memory.py
│── test_agents.py
│── test_approval.py
│── test_supervisor.py
│── check_db.py
```

---

# Knowledge Base

The Retrieval-Augmented Generation (RAG) system retrieves information from the following documents:

* Company Policy
* Pricing Guide
* Technical Manual
* FAQ

located inside the **docs/** folder.

---

# Installation

## 1. Clone the Repository

```bash
git clone https://github.com/monosijray/AI-Customer-Support-Automation-System.git
```

---

## 2. Create Virtual Environment

```bash
python -m venv venv
```

---

## 3. Activate Virtual Environment

### Windows

```bash
venv\Scripts\activate
```

### Linux / macOS

```bash
source venv/bin/activate
```

---

## 4. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 5. Install Ollama

Download and install Ollama from:

https://ollama.com/download

---

## 6. Download the Qwen Model

```bash
ollama pull qwen2.5:3b
```

---

# Running the Project

## Assignment Demonstration

The assignment requires demonstrating five predefined customer queries.

Run:

```bash
python app.py
```

This executes the required demonstration queries covering:

* Sales
* Account
* Technical Support
* Billing with Human Approval
* Memory Recall

---

## Interactive AI Customer Support

To interact with the AI chatbot using your own customer queries, run:

```bash
python interactive_app.py
```

This version uses:

* Ollama
* Qwen2.5:3b
* RAG Retrieval
* SQLite Memory

and allows users to ask their own support-related questions.

---

# Individual Component Testing

### SQLite Memory

```bash
python -m tests.test_memory
```

### Intent Classification

```bash
python -m tests.test_agents
```

### Human Approval

```bash
python -m tests.test_approval
```

### Supervisor Agent

```bash
python -m tests.test_supervisor
```

### Database Schema

```bash
python -m tests.check_db
```
### RAG Retrieval

```bash
python rag.py
```

---

### LangGraph Workflow

```bash
python graph.py
```

---

# Sample Queries

Examples of supported customer queries:

### Sales

* What are your pricing plans?
* Do you offer a free trial?
* Which subscription is best for my business?

### Technical Support

* My application crashes while uploading a file.
* I cannot log into my account.
* Installation fails with an error.

### Billing

* I am unable to proceed with the payment.
* I need a refund.
* I want a copy of my invoice.

### Account

* I forgot my password.
* Update my profile information.
* Deactivate my account.

### Memory

* What was my previous support issue?

---

# Workflow Diagram

The LangGraph workflow diagram is available as:

* workflow.png

---

# Screenshots Included

The submission contains screenshots demonstrating:

* Agent Routing
* Human-in-the-Loop
* RAG Retrieval
* Memory Storage & Recall
* Final Response Generation
* LangGraph Workflow Execution
* Complete System Demonstration

All screenshots are also combined into:

```
screenshots.pdf
```

---

# Future Improvements

* Replace rule-based intent classification with an LLM-based classifier.
* Multi-turn conversational memory.
* Web interface using Streamlit.
* Integration with external CRM systems.
* Email and ticket generation.
* Live customer authentication.
* Multi-language customer support.

---

# Author

**Monosij Ray**

B.Tech – Computer Science & Engineering (AI & ML)

Academic Project – AI-Powered Customer Support Automation System using LangGraph
