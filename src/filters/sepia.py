import cv2
import numpy as np
from .base_filter import BaseFilter


class SepiaFilter(BaseFilter):
    """Applies a warm, vintage sepia tone."""
    
    # Sepia transformation matrix (BGR format)
    SEPIA_KERNEL = np.array([
        [0.272, 0.534, 0.131],
        [0.349, 0.686, 0.168],
        [0.393, 0.769, 0.189]
    ])
    
    def apply(self, frame: np.ndarray) -> np.ndarray:
        sepia = cv2.transform(frame, self.SEPIA_KERNEL)
        # Clip values to valid range [0, 255] and convert to uint8
        return np.clip(sepia, 0, 255).astype(np.uint8)
    
    @property
    def name(self) -> str:
        return "Sepia"