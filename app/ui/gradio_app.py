import gradio as gr


def summarise(text: str) -> str:
    """
    Placeholder summarisation function.
    Later this will call our AI service.
    """
    if not text:
        return "Please enter some text."

    return f"Summary placeholder:\n\n{text[:200]}"


demo = gr.Interface(
    fn=summarise,
    inputs=gr.Textbox(
        label="Document text",
        lines=10,
        placeholder="Paste your document here..."
    ),
    outputs=gr.Textbox(
        label="Summary"
    ),
    title="Document Summariser",
    description="A FastAPI + Gradio AI application",
)


if __name__ == "__main__":
    demo.launch()
