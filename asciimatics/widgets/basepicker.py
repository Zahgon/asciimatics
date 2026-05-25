"""This module implements common func5ion for picker widgets"""
from __future__ import annotations
from abc import ABCMeta
from typing import TYPE_CHECKING, Callable, Optional, Type, Any
from asciimatics.event import KeyboardEvent, MouseEvent, Event
from asciimatics.screen import Screen
from asciimatics.widgets.widget import Widget
if TYPE_CHECKING:
    from asciimatics.effects import Effect


class _BasePicker(Widget, metaclass=ABCMeta):
    """
    Common class for picker widgets.
    """

    __slots__ = ["_on_change", "_child", "_popup"]

    def __init__(self,
                 popup: Type[Any],
                 label: Optional[str] = None,
                 name: Optional[str] = None,
                 on_change: Optional[Callable] = None,
                 **kwargs):
        """
        :param popup: Class to use to handle popup widget.
        :param label: An optional label for the widget.
        :param name: The name for the widget.
        :param on_change: Optional function to call when the selected time changes.

        Also see the common keyword arguments in :py:obj:`.Widget`.
        """
        super().__init__(name, **kwargs)
        self._popup = popup
        self._label = label
        self._on_change = on_change
        self._child: Optional[Effect] = None

    def reset(self):
        pass



    @property
    def value(self):
        """
        The current selected time.
        """
        pass

