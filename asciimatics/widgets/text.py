"""This widget implements a text based input field"""
from __future__ import annotations
from re import match
from typing import Callable, Optional, Union
from asciimatics.event import KeyboardEvent, MouseEvent, Event
from asciimatics.screen import Screen
from asciimatics.widgets.utilities import _find_min_start, _enforce_width, _get_offset
from asciimatics.widgets.widget import Widget


class Text(Widget):
    """
    A Text widget is a single line input field.

    It consists of an optional label and an entry box.
    """

    __slots__ = ["_column", "_start_column", "_on_change", "_validator", "_hide_char", "_max_length"]

    def __init__(self,
                 label: Optional[str] = None,
                 name: Optional[str] = None,
                 on_change: Optional[Callable] = None,
                 validator: Optional[Union[Callable, str]] = None,
                 hide_char: Optional[str] = None,
                 max_length: Optional[int] = None,
                 readonly: bool = False,
                 **kwargs):
        """
        :param label: An optional label for the widget.
        :param name: The name for the widget.
        :param on_change: Optional function to call when text changes.
        :param validator: Optional definition of valid data for this widget.
            This can be a function (which takes the current value and returns True for valid
            content) or a regex string (which must match the entire allowed value).
        :param hide_char: Character to use instead of what the user types - e.g. to hide passwords.
        :param max_length: Optional maximum length of the field.  If set, the widget will limit
            data entry to this length.
        :param readonly: Whether the widget prevents user input to change values.  Default is False.

        Also see the common keyword arguments in :py:obj:`.Widget`.
        """
        super().__init__(name, **kwargs)
        self._label = label
        self._column = 0
        self._start_column = 0
        self._on_change = on_change
        self._validator = validator
        self._hide_char = hide_char
        self._max_length = max_length
        self._readonly = readonly







    @property
    def readonly(self):
        """
        Whether this widget is readonly or not.
        """
        pass


    @property
    def value(self):
        """
        The current value for this Text.
        """
        pass


