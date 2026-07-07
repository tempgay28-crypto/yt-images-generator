import gradio as gr

from ui.script_panel import create_script_panel
from ui.settings_panel import create_settings_panel
from ui.gallery_panel import create_gallery_panel
from ui.progress_panel import create_progress_panel
from ui.callbacks import generate


def create_app():

    with gr.Blocks(
        title="YouTube AI Image Generator",
        theme=gr.themes.Soft(),
    ) as app:

        gr.Markdown("# 🎬 YouTube AI Image Generator")

        # ----------------------------

        script = create_script_panel()

        (
            model,
            style,
            checkpoint,
            width,
            height,
            steps,
            cfg,
            sampler,
            scheduler,
        ) = create_settings_panel()

        generate_btn = gr.Button(
            "🚀 Generate Project",
            variant="primary",
            size="lg",
        )

        status = create_progress_panel()

        gallery = create_gallery_panel()

        # ----------------------------

        generate_btn.click(
            fn=generate,
            inputs=[
                script,
                model,
                style,
                checkpoint,
                width,
                height,
                steps,
                cfg,
                sampler,
                scheduler,
            ],
            outputs=[
                status,
                gallery,
            ],
        )

    return app