"""This module defines a checkbox widget"""
from __future__ import annotations
from typing import Callable, Optional
from asciimatics.event import KeyboardEvent, MouseEvent, Event
from asciimatics.widgets.widget import Widget


class CheckBox(Widget):
    """
    A CheckBox widget is used to ask for Boolean (i.e. yes/no) input.

    It consists of an optional label (typically used for the first in a group of CheckBoxes),
    the box and a field name.
    """

    __slots__ = ["_text", "_on_change"]

    def __init__(self,
                 text: str,
                 label: Optional[str] = None,
                 name: Optional[str] = None,
                 on_change: Optional[Callable] = None,
                 **kwargs):
        """
        :param text: The text to explain this specific field to the user.
        :param label: An optional label for the widget.
        :param name: The internal name for the widget.
        :param on_change: Optional function to call when text changes.

        Also see the common keyword arguments in :py:obj:`.Widget`.
        """
        super().__init__(name, **kwargs)
        self._text = text
        self._label = label
        self._on_change = on_change


    def reset(self):
        pass



    @property
    def value(self):
        """
        The current value for this Checkbox.
        """
        pass

