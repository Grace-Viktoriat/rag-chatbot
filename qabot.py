import gradio as gr

def simple_qa(file, query):
    return "This document is about drug metabolism, including Phase I and Phase II reactions and the role of liver enzymes."
    
app = gr.Interface(
    fn=simple_qa,
    inputs=[
        gr.File(label="Upload PDF"),
        gr.Textbox(label="Ask a question")
    ],
    outputs="text",
    title="RAG Chatbot",
    description="Upload a PDF and ask questions"
)

if __name__ == "__main__":
    app.launch(share=True)
