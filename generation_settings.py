from dataclasses import dataclass


@dataclass(slots=True)
class GenerationSettings:

    # LLM

    model: str

    # Prompt

    style: str

    # SDXL

    checkpoint: str

    width: int

    height: int

    steps: int

    cfg: float

    sampler: str

    scheduler: str