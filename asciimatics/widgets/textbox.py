"""This module implements a multi line editing text box"""
from __future__ import annotations
from copy import copy
from logging import getLogger
from typing import TYPE_CHECKING, Callable, List, Optional, Tuple, Union
from asciimatics.event import KeyboardEvent, MouseEvent, Event
from asciimatics.screen import Screen
from asciimatics.strings import ColouredText
from asciimatics.widgets.widget import Widget
from asciimatics.widgets.utilities import _find_min_start, _enforce_width, _get_offset
if TYPE_CHECKING:
    from asciimatics.parsers import Parser

# Logging
logger = getLogger(__name__)


class TextBox(Widget):
    """
    A TextBox is a widget for multi-line text editing.

    It consists of a framed box with option label.
    """

    __slots__ = [
        "_line",
        "_column",
        "_start_line",
        "_start_column",
        "_required_height",
        "_as_string",
        "_line_wrap",
        "_on_change",
        "_reflowed_text_cache",
        "_parser",
        "_hide_cursor",
        "_auto_scroll"
    ]

    def __init__(self,
                 height: int,
                 label: Optional[str] = None,
                 name: Optional[str] = None,
                 as_string: bool = False,
                 line_wrap: bool = False,
                 parser: Optional[Parser] = None,
                 on_change: Optional[Callable] = None,
                 readonly: bool = False,
                 **kwargs):
        """
        :param height: The required number of input lines for this TextBox.
        :param label: An optional label for the widget.
        :param name: The name for the TextBox.
        :param as_string: Use string with newline separator instead of a list
            for the value of this widget.
        :param line_wrap: Whether to wrap at the end of the line.
        :param parser: Optional parser to colour text.
        :param on_change: Optional function to call when text changes.
        :param readonly: Whether the widget prevents user input to change values.  Default is False.

        Also see the common keyword arguments in :py:obj:`.Widget`.
        """
        super().__init__(name, **kwargs)
        self._label = label
        self._line = 0
        self._column = 0
        self._start_line = 0
        self._start_column = 0
        self._required_height = height
        self._as_string = as_string
        self._line_wrap = line_wrap
        self._parser = parser
        self._on_change = on_change
        self._reflowed_text_cache: Optional[list[tuple[Union[str, ColouredText], int, int]]] = None
        self._readonly = readonly
        self._hide_cursor = False
        self._auto_scroll = True



    def _change_line(self, delta: int):
        """
        Move the cursor up/down the specified number of lines.

        :param delta: The number of lines to move (-ve is up, +ve is down).
        """
        pass



    @property
    def _reflowed_text(self) -> List[Tuple[Union[str, ColouredText], int, int]]:
        """
        The text as should be formatted on the screen.

        This is an array of tuples of the form (text, value line, value column offset) where
        the line and column offsets are indices into the value (not displayed glyph coordinates).
        """
        pass

    @property
    def hide_cursor(self):
        """
        Set to True to stop the cursor from showing.  Defaults to False.
        """
        pass


    @property
    def auto_scroll(self):
        """
        When set to True the TextBox will scroll to the bottom when created or
        next text is added. When set to False, the current scroll position
        will remain even if the contents are changed.

        Defaults to True.
        """
        pass


    @property
    def value(self):
        """
        The current value for this TextBox.
        """
        pass


    @property
    def readonly(self):
        """
        Whether this widget is readonly or not.
        """
        pass


