import cv2
import numpy as np
from .base_filter import BaseFilter


class BlurFilter(BaseFilter):
    """Applies a Gaussian blur to soften the image."""

    def __init__(self, kernel_size: int = 15):
        self.kernel_size = kernel_size  # must be odd

    def apply(self, frame: np.ndarray) -> np.ndarray:
        return cv2.GaussianBlur(frame, (self.kernel_size, self.kernel_size), 0)

    @property
    def name(self) -> str:
        return "Blur"