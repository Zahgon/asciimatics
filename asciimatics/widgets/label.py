"""This mdoule implements a widget to give a text label"""
from __future__ import annotations
from typing import TYPE_CHECKING, Optional
from asciimatics.widgets.widget import Widget
from asciimatics.widgets.utilities import _split_text
if TYPE_CHECKING:
    from asciimatics.event import Event


class Label(Widget):
    """
    A text label.
    """

    __slots__ = ["_text", "_required_height", "_align"]

    def __init__(self, label: str, height: int = 1, align: str = "<", name: Optional[str] = None):
        """
        :param label: The text to be displayed for the Label.
        :param height: Optional height for the label.  Defaults to 1 line.
        :param align: Optional alignment for the Label.  Defaults to left aligned.
            Options are "<" = left, ">" = right and "^" = centre
        :param name: The name of this widget.

        """
        # Labels have no value and so should have no name for look-ups either.
        super().__init__(name, tab_stop=False)

        # Although this is a label, we don't want it to contribute to the layout
        # tab calculations, so leave internal `_label` value as None.
        # Also ensure that the label really is text.
        self._text = str(label)
        self._required_height = height
        self._align = align



    def reset(self):
        pass


    @property
    def text(self):
        """
        The current text for this Label.
        """
        pass


    @property
    def value(self) -> None:
        """
        The current value for this Label.
        """
        pass

