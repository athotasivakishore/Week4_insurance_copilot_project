Create a Python environment and install dependencies:
    python -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt

    uvicorn app.main:app --reload

    streamlit run frontend/app_ui.py