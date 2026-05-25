"""
This module implements a typewriter renderer.
"""
from typing import Iterator, List, Tuple, Optional
from asciimatics.renderers.base import Renderer, DynamicRenderer


class Typewriter(DynamicRenderer):
    """
    Renderer to create a typewriter effect based on a specified source.
    """

    def __init__(self, source: Renderer):
        """
        :param source: Source renderer to by typed.
        """
        super().__init__(source.max_height, source.max_width)
        self._source = source
        self._count = 0



