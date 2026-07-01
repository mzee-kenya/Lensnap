"""
Filters package for Lensnap.
Exposes all available filters and a registry.
"""

from .base_filter import BaseFilter
from .grayscale import GrayscaleFilter
from .sepia import SepiaFilter
from .blur import BlurFilter
from .edges import EdgeFilter
from .emboss import EmbossFilter
from .pencil import PencilFilter
from .frame import (
    FrameWhiteFilter,
    FrameBlackFilter,
    FrameGoldFilter,
    FrameVintageFilter,
)

# List of all filter classes – add new ones here
ALL_FILTERS = [
    GrayscaleFilter,
    SepiaFilter,
    BlurFilter,
    EdgeFilter,
    EmbossFilter,
    PencilFilter,
    FrameWhiteFilter,
    FrameBlackFilter,
    FrameGoldFilter,
    FrameVintageFilter,
]

def create_filter_instances():
    """Returns a dict: {filter_name: filter_instance} for all filters."""
    return {filter_cls().name: filter_cls() for filter_cls in ALL_FILTERS}