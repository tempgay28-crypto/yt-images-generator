import gradio as gr


def create_gallery_panel():

    with gr.Group():

        gr.Markdown("## 🖼 Generated Images")

        gallery = gr.Gallery(
            label="Images",
            columns=3,
            rows=2,
            height=600,
            object_fit="contain",
        )

    return gallery