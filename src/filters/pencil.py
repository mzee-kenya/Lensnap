import cv2
import numpy as np
from .base_filter import BaseFilter


class PencilFilter(BaseFilter):
    """Converts image to a pencil sketch (grayscale)."""

    def apply(self, frame: np.ndarray) -> np.ndarray:
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        # Invert and blur
        inv = 255 - gray
        blur = cv2.GaussianBlur(inv, (21, 21), 0)
        # Blend using divide operation
        sketch = cv2.divide(gray, 255 - blur, scale=256)
        return cv2.cvtColor(sketch, cv2.COLOR_GRAY2BGR)

    @property
    def name(self) -> str:
        return "Pencil"