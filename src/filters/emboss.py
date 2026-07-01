import cv2
import numpy as np
from .base_filter import BaseFilter


class EmbossFilter(BaseFilter):
    """Creates an embossed 3D effect using a convolution kernel."""

    # Emboss kernel (common 3x3)
    KERNEL = np.array([
        [-2, -1, 0],
        [-1,  1, 1],
        [ 0,  1, 2]
    ], dtype=np.float32)

    def apply(self, frame: np.ndarray) -> np.ndarray:
        # Apply kernel to each channel
        embossed = cv2.filter2D(frame, -1, self.KERNEL)
        # Add a constant gray offset for better visibility
        embossed = cv2.add(embossed, 128)
        return np.clip(embossed, 0, 255).astype(np.uint8)

    @property
    def name(self) -> str:
        return "Emboss"