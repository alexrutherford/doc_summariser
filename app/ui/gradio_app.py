import gradio as gr
from services.api import get_openai_response
from api.documents import create_summary

def summarise(text: str) -> str:
    """
    Placeholder summarisation function.
    Later this will call our AI service.
    """
    if not text:
        return "Please enter some text."

    return get_openai_response(text)


demo = gr.Interface(
    fn=create_summary,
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


#if __name__ == "__main__":
#    demo.launch()
