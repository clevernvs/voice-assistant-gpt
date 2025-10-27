import os
from typing import List, Dict, Optional

import whisper
from openai import OpenAI
from app.prompts import STARTING_PROMPT, PROMPTS, ACTIONS


class Discussion:
    """
    Controla a interação com o assistente de voz usando OpenAI e Whisper.
    """

    def __init__(self) -> None:
        self.state: str = "START"
        self.previous_state: Optional[str] = None
        self.messages_history: List[Dict[str, str]] = [
            {"role": "user", "content": STARTING_PROMPT}
        ]
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        self.stt_model = whisper.load_model("base")

    # -----------------------------------------------------------------------
    # 🔮 Geração de respostas via ChatGPT
    # -----------------------------------------------------------------------
    def generate_answer(self, messages: List[Dict[str, str]]) -> str:
        response = self.client.chat.completions.create(
            model="gpt-4o-mini",
            messages=messages
        )
        return response.choices[0].message.content.strip()

    # -----------------------------------------------------------------------
    # ♻️ Controle de estados
    # -----------------------------------------------------------------------
    def reset(self, start_state: str = "START") -> None:
        self.messages_history = [{"role": "user", "content": STARTING_PROMPT}]
        self.state = start_state
        self.previous_state = None

    def set_state(self, new_state: str) -> None:
        self.previous_state = self.state
        self.state = new_state

    def revert_state(self) -> None:
        if self.previous_state:
            self.state, self.previous_state = self.previous_state, None

    # -----------------------------------------------------------------------
    # ⚙️ Ações
    # -----------------------------------------------------------------------
    def do_action(self, action: str) -> None:
        """Executa ações específicas."""
        print(f"[DEBUG] Performing action: {action}")
        if action.startswith("ACTION_WRITE_EMAIL"):
            print("✅ Simulando envio de e-mail... (mock)")

    # -----------------------------------------------------------------------
    # 🎙️ Transcrição de áudio
    # -----------------------------------------------------------------------
    def transcribe(self, file_path: str) -> str:
        """Transcreve o áudio usando Whisper."""
        result = self.stt_model.transcribe(file_path)
        return result.get("text", "").strip()

    # -----------------------------------------------------------------------
    # 💬 Lógica principal da conversa
    # -----------------------------------------------------------------------
    def discuss(self, user_input: Optional[str] = None) -> str:
        if user_input:
            self.messages_history.append(
                {"role": "user", "content": user_input})

        completion = self.generate_answer(
            self.messages_history +
            [{"role": "user", "content": PROMPTS[self.state]}]
        )

        # 1️⃣ Ação
        if completion.split("|")[0].strip() in ACTIONS:
            action = completion.split("|")[0].strip()
            self.set_state(action)
            self.do_action(completion)
            return self.discuss()

        # 2️⃣ Mudança de estado
        elif completion in PROMPTS:
            self.set_state(completion)
            return self.discuss()

        # 3️⃣ Resposta direta
        self.messages_history.append(
            {"role": "assistant", "content": completion})

        if self.state != "MORE":
            self.reset()
        else:
            self.revert_state()

        return completion

    # -----------------------------------------------------------------------
    # 🗣️ Entrada por áudio
    # -----------------------------------------------------------------------
    def discuss_from_audio(self, file_path: Optional[str]) -> str:
        if not file_path:
            return ""
        transcript = self.transcribe(file_path)
        return self.discuss(f"[User] {transcript}")
