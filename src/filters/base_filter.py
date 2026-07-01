"""
BaseFilter - Abstract interface for all image filters in Lensnap.
Every filter must inherit from this class and implement the apply() method.
"""

from abc import ABC, abstractmethod
import numpy as np


class BaseFilter(ABC):
    """
    Abstract base class for image filters.
    All filters must implement the apply() method.
    """
    
    @abstractmethod
    def apply(self, frame: np.ndarray) -> np.ndarray:
        """
        Apply the filter to an input frame.
        
        Args:
            frame: A BGR image as a NumPy array (H x W x 3).
            
        Returns:
            The filtered image as a NumPy array (same shape as input).
        """
        pass
    
    @property
    @abstractmethod
    def name(self) -> str:
        """Human-readable name of the filter (e.g., 'Grayscale')."""
        pass