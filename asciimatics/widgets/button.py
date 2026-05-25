"""This module defines a button widget"""
from __future__ import annotations
from typing import Callable, Optional
from asciimatics.event import KeyboardEvent, MouseEvent, Event
from asciimatics.widgets.widget import Widget


class Button(Widget):
    """
    A Button widget to be  displayed in a Frame.

    It is typically used to represent a desired action for te user to invoke (e.g. a submit button
    on a form).
    """

    __slots__ = ["_text", "_text_raw", "_add_box", "_on_click"]

    def __init__(self,
                 text: str,
                 on_click: Callable,
                 label: Optional[str] = None,
                 add_box: bool = True,
                 name: Optional[str] = None,
                 **kwargs):
        """
        :param text: The text for the button.
        :param on_click: The function to invoke when the button is clicked.
        :param label: An optional label for the widget.
        :param add_box: Whether to wrap the text with chevrons.
        :param name: The name of this widget.

        Also see the common keyword arguments in :py:obj:`.Widget`.
        """
        super().__init__(name, **kwargs)
        self._add_box = add_box
        self.text = text
        self._on_click = on_click
        self._label = label






    @property
    def text(self):
        """
        The current text for this Button.
        """
        pass


    @property
    def value(self):
        """
        The current value for this Button.
        """
        pass

