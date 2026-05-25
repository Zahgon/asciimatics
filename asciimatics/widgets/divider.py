"""This module defines a divider between widgets"""
from __future__ import annotations
from typing import TYPE_CHECKING, Optional
from asciimatics.widgets.widget import Widget
if TYPE_CHECKING:
    from asciimatics.event import Event
    from asciimatics.widgets.frame import Frame


class Divider(Widget):
    """
    A divider to break up a group of widgets.
    """

    __slots__ = ["_draw_line", "_required_height", "_line_char"]

    def __init__(self, draw_line: bool = True, height: int = 1, line_char: Optional[str] = None):
        """
        :param draw_line: Whether to draw a line in the centre of the gap.
        :param height: The required vertical gap.
        :param line_char: Optional character to use for drawing the line.
        """
        # Dividers have no value and so should have no name for look-ups either.
        super().__init__(None, tab_stop=False)
        self._draw_line = draw_line
        self._required_height = height
        self._line_char = line_char




    def reset(self):
        pass


    @property
    def value(self):
        """
        The current value for this Divider.
        """
        pass

