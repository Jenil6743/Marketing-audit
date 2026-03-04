# Marketing Audit API 🚀

An automated **Google Business Profile (GBP) Audit** system built with **FastAPI**, **Apify**, and **Groq Cloud**. This tool scrapes GBP data, analyzes it using AI (Groq), and provides actionable insights and scores for local businesses.

---

## ✨ Features

- **Automated Scraping**: Uses Apify's Google Maps Scraper to fetch real-time business data.
- **AI Analysis**: Generates comprehensive marketing audits using Groq Cloud's Llama 3 models.
- **Scoring Engine**: Evaluates business profiles across multiple dimensions (reviews, completeness, photos, etc.).
- **Google Sheets Integration**: Automatically exports audit results to Google Sheets for client reporting.
- **FastAPI Backend**: High-performance, asynchronous API with built-in CORS for frontend integration.

---

## 🛠️ Tech Stack

- **Backend**: Python 3.11+, FastAPI, Pydantic
- **AI/LLM**: Groq Cloud (Llama 3)
- **Scraping**: Apify API
- **Directives**: Google Sheets API (via `credentials.json`)
- **Task Management**: Simple job store for tracking audit progress.

---

## 🚀 Getting Started

### 1. Clone the Repository
```bash
git clone <your-repo-url>
cd Marketing_audit
```

### 2. Set Up Environment
Create a `.env` file in the root directory and add your API keys:
```env
APIFY_API_TOKEN=your_apify_token
GROQ_API_KEY=your_groq_key
FRONTEND_URL=http://localhost:3000
SHEET_ID=your_google_sheet_id
```

### 3. Google API Setup
Place your Google Cloud Service Account `credentials.json` file in the root directory to enable Google Sheets integration.

### 4. Install Dependencies
```bash
pip install -r requirements.txt
```

### 5. Run the API
```bash
uvicorn main:app --reload
```
The API will be available at `http://127.0.0.1:8000`. You can access the Interactive Swagger docs at `http://127.0.0.1:8000/docs`.

---

## 📁 Project Structure

- `main.py`: Entry point for the FastAPI application.
- `routers/`: API route definitions (e.g., `/api/audit`).
- `services/`: Core logic for scraping, analysis, and scoring:
  - `apify_service.py`: Interaction with Apify API.
  - `groq_service.py`: LLM integration for audit generation.
  - `scoring_service.py`: Logic for calculating audit scores.
  - `sheets_service.py`: Google Sheets export functionality.
- `models/`: Pydantic models for data validation.
- `config.py`: Configuration management and environment variables.

---

## 📜 License
[MIT License](LICENSE) (or mention your preferred license)
