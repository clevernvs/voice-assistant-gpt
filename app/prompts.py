"""
Definição dos prompts e estados do assistente de voz.
"""

STARTING_PROMPT = (
    "You are an assistant.\n"
    "You can discuss with the user, or perform email tasks. "
    "Emails require subject, recipient, and body.\n"
    "You will receive either instructions starting with [Instruction], "
    "or user input starting with [User]. Follow the instructions."
)

PROMPTS = {
    "START": (
        '[Instruction] Write WRITE_EMAIL if the user wants to write an email, '
        '"QUESTION" if the user has a precise question, "OTHER" otherwise. Only write one word.'
    ),
    "QUESTION": (
        '[Instruction] If you can answer the question, write "ANSWER"; '
        'if you need more information, write "MORE"; '
        'if you cannot answer, write "OTHER". Only write one word.'
    ),
    "ANSWER": "[Instruction] Answer the user\'s question.",
    "MORE": (
        "[Instruction] Ask the user for more information as specified by previous instructions."
    ),
    "OTHER": (
        "[Instruction] Give a polite answer or greeting if the user is making polite conversation. "
        "Else, answer that you cannot do the action."
    ),
    "WRITE_EMAIL": (
        "[Instruction] If the subject, recipient, or body is missing, answer 'MORE'. "
        "Else, answer 'ACTION_WRITE_EMAIL | subject:subject, recipient:recipient, message:message'."
    ),
    "ACTION_WRITE_EMAIL": (
        "[Instruction] The mail has been sent. Inform the user that the action is done."
    ),
}

ACTIONS = {"ACTION_WRITE_EMAIL"}
