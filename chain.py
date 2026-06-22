from dotenv import load_dotenv

import logging

from langchain_openai import ChatOpenAI

from langchain_core.prompts import (
    ChatPromptTemplate,
    FewShotChatMessagePromptTemplate
)

from langchain_core.output_parsers import StrOutputParser

from .prompts import (
    FEW_SHOT_EXAMPLES,
    INSURANCE_SYSTEM_PROMPT
)

from .memory import (
    get_memory,
    save_message
)

from .logger import log_chat

from tenacity import (
    retry,
    stop_after_attempt,
    wait_exponential,
    before_sleep_log
)

load_dotenv()


# ==========================================================
# LOGGING CONFIGURATION
# ==========================================================

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)


# ==========================================================
# LLM
# ==========================================================

llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0.1
)

# ==========================================================
# FEW SHOT EXAMPLES
# ==========================================================

example_prompt = ChatPromptTemplate.from_messages(
    [
        ("human", "{input}"),
        ("ai", "{output}")
    ]
)

few_shot = FewShotChatMessagePromptTemplate(
    example_prompt=example_prompt,
    examples=FEW_SHOT_EXAMPLES
)

# ==========================================================
# MAIN PROMPT
# ==========================================================

prompt = ChatPromptTemplate.from_messages(
    [
        ("system", INSURANCE_SYSTEM_PROMPT),
        few_shot,
        ("human", "{input}")
    ]
)

parser = StrOutputParser()

chain = prompt | llm | parser


# ==========================================================
# RETRYABLE LLM INVOCATION
# ==========================================================

@retry(
    stop=stop_after_attempt(3),
    wait=wait_exponential(
        multiplier=1,
        min=2,
        max=10
    ),
    before_sleep=before_sleep_log(
        logger,
        logging.WARNING
    ),
    reraise=True
)
def invoke_chain(prompt_input: str):
    """
    Invokes the LLM chain with retry support.

    Retry Strategy:
    - Maximum 3 attempts
    - Exponential backoff
    - Logs retry attempts
    """

    logger.info(
        "Invoking LLM chain..."
    )

    return chain.invoke(
        {
            "input": prompt_input
        }
    )


# ==========================================================
# CHAT FUNCTION
# ==========================================================

def chat(
    session_id: str,
    message: str
):

    logger.info(
        f"New chat request received. Session: {session_id}"
    )

    # Load memory
    history = get_memory(session_id)

    history_text = "\n".join(
        [
            f"User: {item['user']}\nAssistant: {item['assistant']}"
            for item in history
        ]
    )

    prompt_input = f"""
Previous Conversation:
{history_text}

Current Question:
{message}
"""

    # Invoke LLM with retry support
    result = invoke_chain(
        prompt_input
    )

    # Save conversation memory
    save_message(
        session_id,
        message,
        result
    )

    logger.info(
        f"Conversation saved for Session: {session_id}"
    )

    # Persist chat logs
    log_chat(
        session_id=session_id,
        query=message,
        response=result
    )

    logger.info(
        f"Chat logged successfully. Session: {session_id}"
    )

    return result