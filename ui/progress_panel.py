import gradio as gr


def create_progress_panel():

    with gr.Group():

        gr.Markdown("## 📋 Status")

        status = gr.Textbox(
            label="Progress",
            lines=8,
            interactive=False,
        )

    return status