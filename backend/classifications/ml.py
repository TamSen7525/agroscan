"""
ML inference stub.

Replace the body of `run_model` with real model loading/inference
when the actual model weights are available.
"""
import os
import random
from pathlib import Path

from PIL import Image, ImageDraw


# --------------------------------------------------------------------------- #
#  Real model placeholder — swap this block with actual model loading          #
# --------------------------------------------------------------------------- #
_MODEL = None  # e.g. torch.load(...)


def _load_model():
    """Load the model once. Override this with real logic."""
    global _MODEL
    _MODEL = "stub"  # replace with: model = torch.load(weights_path); model.eval()


# --------------------------------------------------------------------------- #
#  Inference                                                                   #
# --------------------------------------------------------------------------- #

# Category colors (RGBA)
CATEGORY_COLORS = {
    "Пашня":      (186, 225, 155, 180),
    "Дорога":     (200, 200, 200, 180),
    "Лесополоса": (34,  139, 34,  180),
    "Залежь":     (205, 133, 63,  180),
}


def run_model(original_image_path: str, result_save_path: str) -> str:
    """
    Run the classification model on *original_image_path* and save the
    result (colour mask overlay) to *result_save_path*.

    Returns the result save path on success, raises on error.
    """
    if _MODEL is None:
        _load_model()

    src = Image.open(original_image_path).convert("RGBA")
    w, h = src.size

    overlay = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)

    # ------------------------------------------------------------------ #
    # STUB: draw random colour rectangles simulating segmentation zones   #
    # Replace with: mask = model.predict(src); overlay = colorise(mask)  #
    # ------------------------------------------------------------------ #
    categories = list(CATEGORY_COLORS.items())
    random.shuffle(categories)

    rows, cols = 3, 3
    cell_w, cell_h = w // cols, h // rows
    for r in range(rows):
        for c in range(cols):
            name, color = categories[(r * cols + c) % len(categories)]
            x0, y0 = c * cell_w, r * cell_h
            x1, y1 = x0 + cell_w, y0 + cell_h
            draw.rectangle([x0, y0, x1, y1], fill=color)
            # simple label
            draw.text((x0 + 4, y0 + 4), name, fill=(255, 255, 255, 230))

    composite = Image.alpha_composite(src, overlay).convert("RGB")

    Path(result_save_path).parent.mkdir(parents=True, exist_ok=True)
    composite.save(result_save_path)
    return result_save_path
