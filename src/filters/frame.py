"""
Frame filters for Lensnap – adds a decorative border around the video.
"""

import cv2
import numpy as np
from .base_filter import BaseFilter


class FrameFilter(BaseFilter):
    """
    Base class for frame filters.
    Adds a solid‑color border around the video.
    Subclass to define different colors.
    """
    def __init__(self, color=(255, 255, 255), thickness=25):
        """
        Args:
            color: BGR tuple (default: white)
            thickness: border thickness in pixels
        """
        self.color = color
        self.thickness = thickness

    def apply(self, frame: np.ndarray) -> np.ndarray:
        # Add border using OpenCV's copyMakeBorder
        return cv2.copyMakeBorder(
            frame,
            self.thickness, self.thickness,
            self.thickness, self.thickness,
            cv2.BORDER_CONSTANT,
            value=self.color
        )

    @property
    def name(self) -> str:
        return "Frame"


# -------------------------------------------------------------------
# Pre‑defined frame styles (subclasses with fixed colors)
# -------------------------------------------------------------------

class FrameWhiteFilter(FrameFilter):
    def __init__(self):
        super().__init__(color=(255, 255, 255), thickness=25)

    @property
    def name(self) -> str:
        return "Frame (White)"


class FrameBlackFilter(FrameFilter):
    def __init__(self):
        super().__init__(color=(0, 0, 0), thickness=25)

    @property
    def name(self) -> str:
        return "Frame (Black)"


class FrameGoldFilter(FrameFilter):
    def __init__(self):
        super().__init__(color=(0, 165, 255), thickness=25)  # BGR gold

    @property
    def name(self) -> str:
        return "Frame (Gold)"


class FrameVintageFilter(FrameFilter):
    def __init__(self):
        super().__init__(color=(30, 20, 10), thickness=25)  # dark brown

    @property
    def name(self) -> str:
        return "Frame (Vintage)"