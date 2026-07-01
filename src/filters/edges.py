import cv2
import numpy as np
from .base_filter import BaseFilter


class EdgeFilter(BaseFilter):
    """Detects edges using Canny and returns them as a color image."""

    def apply(self, frame: np.ndarray) -> np.ndarray:
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        edges = cv2.Canny(gray, 100, 200)
        # Convert back to 3-channel for display/recording
        return cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)

    @property
    def name(self) -> str:
        return "Edges"