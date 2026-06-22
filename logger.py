import json
from datetime import datetime

def log_chat(
    session_id,
    query,
    response
):

    log_entry = {
        "timestamp": str(datetime.now()),
        "session_id": session_id,
        "query": query,
        "response": response
    }

    with open(
        "logs/chat_logs.json1",
        "a",
        encoding="utf-8"
    ) as f:

        f.write(
            json.dumps(
                log_entry,
                ensure_ascii=False
            )
            + "\n"
        )