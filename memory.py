# ==========================================================
# SIMPLE SESSION MEMORY STORE
# ==========================================================

_memory_store = {}


def get_memory(session_id: str):
    """
    Get conversation history for a session.
    """

    if session_id not in _memory_store:
        _memory_store[session_id] = []

    return _memory_store[session_id]


def save_message(
    session_id: str,
    user_message: str,
    assistant_message: str
):
    """
    Save conversation history.
    Retain last 20 exchanges.
    """

    if session_id not in _memory_store:
        _memory_store[session_id] = []

    _memory_store[session_id].append(
        {
            "user": user_message,
            "assistant": assistant_message
        }
    )

    _memory_store[session_id] = _memory_store[
        session_id
    ][-20:]


def reset_memory(session_id: str):

    if session_id in _memory_store:
        del _memory_store[session_id]

    return True


def clear_all_memory():

    _memory_store.clear()

    return True