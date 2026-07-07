import gradio as gr


def create_script_panel():
    """
    Creates the script input section.
    Returns the Gradio component so other modules
    can use it.
    """

    with gr.Group():

        gr.Markdown("## 📝 Script")

        script = gr.Textbox(
            label="YouTube Script",
            placeholder="Paste your YouTube script here...",
            lines=18,
            max_lines=25,
            # show_copy_button=True,
        )

    return script