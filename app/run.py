import gradio as gr
from app.discussion import Discussion


def main():
    discussion = Discussion()

    gr.Interface(
        fn=discussion.discuss_from_audio,
        inputs=gr.Audio(sources="microphone", type="filepath"),
        outputs="text",
        live=True,
        theme=gr.themes.Soft(),
        title="🎙️ Voice Assistant ChatGPT + Whisper",
    ).launch()


if __name__ == "__main__":
    main()
