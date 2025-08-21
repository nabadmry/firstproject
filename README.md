# Proo Backend

## Setup
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## Endpoints
- `/api/news` → fetch news from NewsAPI (needs API key in `.env`)
- `/api/upload` → upload file (returns filename + size)
- `/` → health check
