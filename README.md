# AutoBrand AI

## How to Run locally

### 1. Start the Backend (FastAPI)

Open a new terminal and run:

```bash
cd backend
# Create virtual environment (optional but recommended)
python -m venv venv
# On Windows:
venv\Scripts\activate
# On Mac/Linux:
# source venv/bin/activate

pip install -r requirements.txt
uvicorn main:app --reload
```

The backend will start at `http://localhost:8000`.

### 2. Start the Frontend (Next.js)

Open a second terminal and run:

```bash
cd frontend
npm install
npm run dev
```

The frontend will start at `http://localhost:3000`.
