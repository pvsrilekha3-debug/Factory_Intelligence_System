import re


def format_answer(answer):

    if not answer:
        return "No matching information found."

    answer = " ".join(answer.split())

    # Highlight alarm codes
    answer = re.sub(
        r"(E-\d+|ERR-\d+)",
        r"🔴 \1",
        answer
    )

    formatted = (
        "📄 Factory Knowledge Base\n\n"
        + answer
    )

    return formatted