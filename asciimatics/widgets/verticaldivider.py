"""This module implements a vertical division between widgets"""
from __future__ import annotations
from typing import Optional
from asciimatics.widgets.widget import Widget
from asciimatics.event import Event


class VerticalDivider(Widget):
    """
    A vertical divider for separating columns.

    This widget should be put into a column of its own in the Layout.
    """

    __slots__ = ["_required_height"]

    def __init__(self, height: int = Widget.FILL_COLUMN):
        """
        :param height: The required height for this divider.
        """
        super().__init__(None, tab_stop=False)
        self._required_height = height



    def reset(self):
        pass


    @property
    def value(self) -> None:
        """
        The current value for this VerticalDivider.
        """
        pass

