"""This module implements the widget for radio buttons"""
from __future__ import annotations
from typing import Callable, List, Optional, Tuple
from asciimatics.event import KeyboardEvent, MouseEvent, Event
from asciimatics.screen import Screen
from asciimatics.widgets.widget import Widget


class RadioButtons(Widget):
    """
    A RadioButtons widget is used to ask for one of a list of values to be selected by the user.

    It consists of an optional label and then a list of selection bullets with field names.
    """

    __slots__ = ["_options", "_selection", "_start_column", "_on_change"]

    def __init__(self,
                 options: List[Tuple[str, int]],
                 label: Optional[str] = None,
                 name: Optional[str] = None,
                 on_change: Optional[Callable] = None,
                 **kwargs):
        """
        :param options: A list of (text, value) tuples for each radio button.
        :param label: An optional label for the widget.
        :param name: The internal name for the widget.
        :param on_change: Optional function to call when text changes.

        Also see the common keyword arguments in :py:obj:`.Widget`.
        """
        super().__init__(name, **kwargs)
        self._options = options
        self._label = label
        self._selection = 0
        self._start_column = 0
        self._on_change = on_change


    def reset(self):
        pass



    @property
    def value(self):
        """
        The current value for these RadioButtons.
        """
        pass

