from pathlib import Path
import gradio as gr

from config import (
    MODEL_NAME,
    DEFAULT_STYLE,
    CHECKPOINT,
    IMAGE_WIDTH,
    IMAGE_HEIGHT,
    STEPS,
    CFG,
    SAMPLER,
    SCHEDULER,
)

# ----------------------------------------------------------
# Change this only if your ComfyUI installation changes
# ----------------------------------------------------------

CHECKPOINT_FOLDER = Path(
    r"D:\Comfy-Desktop\ComfyUI-Shared\models\checkpoints"
)

STYLE_FOLDER = Path("styles")


# ----------------------------------------------------------


def get_styles():

    if not STYLE_FOLDER.exists():
        return [DEFAULT_STYLE]

    styles = sorted(
        file.stem
        for file in STYLE_FOLDER.glob("*.txt")
    )

    if not styles:
        styles = [DEFAULT_STYLE]

    return styles


# ----------------------------------------------------------


def get_checkpoints():

    if not CHECKPOINT_FOLDER.exists():
        return [CHECKPOINT]

    checkpoints = sorted(
        file.name
        for file in CHECKPOINT_FOLDER.glob("*.safetensors")
    )

    if not checkpoints:
        checkpoints = [CHECKPOINT]

    return checkpoints


# ----------------------------------------------------------


def create_settings_panel():

    with gr.Group():

        gr.Markdown("## ⚙ Settings")

        with gr.Row():

            model = gr.Dropdown(
                choices=[MODEL_NAME],
                value=MODEL_NAME,
                label="LLM",
            )

            style = gr.Dropdown(
                choices=get_styles(),
                value=DEFAULT_STYLE,
                label="Style",
            )

            checkpoint = gr.Dropdown(
                choices=get_checkpoints(),
                value=CHECKPOINT,
                label="Checkpoint",
            )

        with gr.Row():

            width = gr.Number(
                value=IMAGE_WIDTH,
                label="Width",
            )

            height = gr.Number(
                value=IMAGE_HEIGHT,
                label="Height",
            )

            steps = gr.Number(
                value=STEPS,
                label="Steps",
            )

            cfg = gr.Number(
                value=CFG,
                label="CFG",
            )

        with gr.Row():

            sampler = gr.Dropdown(
                choices=[SAMPLER],
                value=SAMPLER,
                label="Sampler",
            )

            scheduler = gr.Dropdown(
                choices=[SCHEDULER],
                value=SCHEDULER,
                label="Scheduler",
            )

    return (
        model,
        style,
        checkpoint,
        width,
        height,
        steps,
        cfg,
        sampler,
        scheduler,
    )