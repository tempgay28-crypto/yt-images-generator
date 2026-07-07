from pipeline import Pipeline
from generation_settings import GenerationSettings

pipeline = Pipeline()


def generate(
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
):

    if not script.strip():
        return "Please enter a script.", []

    # settings = {
    #     "model": model,
    #     "style": style,
    #     "checkpoint": checkpoint,
    #     "width": int(width),
    #     "height": int(height),
    #     "steps": int(steps),
    #     "cfg": float(cfg),
    #     "sampler": sampler,
    #     "scheduler": scheduler,
    # }
    settings = GenerationSettings(
        model=model,
        style=style,
        checkpoint=checkpoint,
        width=int(width),
        height=int(height),
        steps=int(steps),
        cfg=float(cfg),
        sampler=sampler,
        scheduler=scheduler,
    )

    try:

        project = pipeline.run(
            script,
            settings
        )

        images = sorted(
            (project / "images").glob("*.png")
        )

        status = (
            f"✅ Project Completed\n\n"
            f"Project : {project.name}\n"
            f"Scenes  : {len(images)}\n"
            f"Style   : {style}\n"
            f"Model   : {checkpoint}"
        )

        return status, images

    except Exception as e:

        return str(e), []