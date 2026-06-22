from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from dotenv import load_dotenv

from .chain import chat
from .memory import reset_memory
from .model import ChatRequest, ChatResponse

load_dotenv()


# ==========================================================
# FASTAPI APP
# ==========================================================

app = FastAPI(
    title="Insurance Policy Co-Pilot",
    description="LangChain powered Insurance Recommendation Assistant"
)


# ==========================================================
# CORS
# ==========================================================

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ==========================================================
# CHAT ENDPOINT
# ==========================================================

@app.post(
    "/chat",
    response_model=ChatResponse
)
def chat_endpoint(req: ChatRequest):

    try:

        result = chat(
            session_id=req.session_id,
            message=req.message
        )

        return ChatResponse(
            session_id=req.session_id,
            response=result
        )

    except Exception as exc:

        raise HTTPException(
            status_code=500,
            detail=str(exc)
        )


# ==========================================================
# RESET ENDPOINT
# ==========================================================

@app.post("/reset")
def reset_endpoint(
    session_id: str
):

    reset_memory(session_id)

    return {
        "status": "success",
        "message": f"Memory reset for session {session_id}"
    }


# ==========================================================
# HEALTH ENDPOINT
# ==========================================================

@app.get("/health")
def health():

    return {
        "status": "UP",
        "application": "Insurance Policy Co-Pilot",
        "model": "gpt-4o-mini"
    }