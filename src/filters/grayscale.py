import cv2
import numpy as np
from .base_filter import BaseFilter


class GrayscaleFilter(BaseFilter):
    """Converts BGR image to grayscale (kept as 3-channel BGR)."""
    
    def apply(self, frame: np.ndarray) -> np.ndarray:
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        return cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR)
    
    @property
    def name(self) -> str:
        return "Grayscale"