
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

MODEL = "gpt-4o-mini"
SYSTEM_PROMPT = "You are concise."

client = OpenAI()


def call(
    question: str,
    system: str = SYSTEM_PROMPT,
    temperature: float = 0.0,
):
    """Send one question and return the complete response object."""
    return client.chat.completions.create(
        model=MODEL,
        temperature=temperature,
        messages=[
            {"role": "system", "content": system},
            {"role": "user", "content": question},
        ],
    )


def ask(
    question: str,
    system: str = SYSTEM_PROMPT,
    temperature: float = 0.0,
) -> str:
    """Send one question and return only the answer text."""
    return call(question, system, temperature).choices[0].message.content