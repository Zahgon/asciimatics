"""This is the baseclass for list box types"""
from datetime import datetime, timedelta
from abc import ABCMeta, abstractmethod
from typing import Any, Callable, List, Optional, Tuple, Union
from asciimatics.event import KeyboardEvent, MouseEvent, Event
from asciimatics.screen import Screen
from asciimatics.widgets.widget import Widget
from asciimatics.widgets.scrollbar import _ScrollBar
from asciimatics.parsers import Parser
from asciimatics.strings import ColouredText


class _BaseListBox(Widget, metaclass=ABCMeta):
    """
    An Internal class to contain common function between list box types.
    """

    __slots__ = [
        "_options",
        "_titles",
        "_line",
        "_start_line",
        "_start_char",
        "_required_height",
        "_on_change",
        "_on_select",
        "_validator",
        "_search",
        "_last_search",
        "_scroll_bar",
        "_parser"
    ]

    def __init__(self,
                 height: int,
                 options: Union[List[Tuple[str, int]], List[Tuple[List[str], int]]],
                 titles: Optional[List[Union[ColouredText, str]]] = None,
                 label: Optional[str] = None,
                 name: Optional[str] = None,
                 parser: Optional[Parser] = None,
                 on_change: Optional[Callable] = None,
                 on_select: Optional[Callable] = None,
                 validator: Optional[Callable] = None):
        """
        :param height: The required number of input lines for this widget.
        :param options: The options for each row in the widget.
        :param label: An optional label for the widget.
        :param name: The name for the widget.
        :param parser: Optional parser to colour text.
        :param on_change: Optional function to call when selection changes.
        :param on_select: Optional function to call when the user actually selects an entry from
            this list - e.g. by double-clicking or pressing Enter.
        :param validator: Optional function to validate selection for this widget.
        """
        super().__init__(name)
        self._titles = titles
        self._label = label
        self._parser = parser
        self._options = self._parse_options(options)
        self._line = 0
        self._value = None
        self._start_line = 0
        self._start_char = 0
        self._required_height = height
        self._on_change = on_change
        self._on_select = on_select
        self._validator = validator
        self._search = ""
        self._last_search = datetime.now()
        self._scroll_bar: Optional[_ScrollBar] = None

    def reset(self):
        pass


    def _add_or_remove_scrollbar(self, width: int, height: int, dy: int):
        """
        Add or remove a scrollbar from this listbox based on height and available options.

        :param width: Width of the Listbox
        :param height: Height of the Listbox.
        :param dy: Vertical offset from top of widget.
        """
        pass

    def _get_pos(self) -> float:
        """
        Get current position for scroll bar.
        """
        pass

    def _set_pos(self, pos: float):
        """
        Set current position for scroll bar.
        """
        pass

    @abstractmethod
    def _find_option(self, search_value):
        """
        Internal function called by the BaseListBox to do a text search on user input.

        :param search_value: The string value to search for in the list.
        :return: The value of the matching option (or None if nothing matches).
        """


    @property
    def start_line(self):
        """
        The line that will be drawn at the top of the visible section of this list.
        """
        pass


    @property
    def value(self):
        """
        The current value for this list box.
        """
        pass


    def _parse_options(self, options: Union[List[Tuple[str, int]], List[Tuple[List[str], int]]]) -> List[Any]:
        """
        Parse a the options list for ColouredText.

        :param options: the options list to parse
        :returns: the options list parsed and converted to ColouredText as needed.
        """
        pass

    @abstractmethod
    def _max_len(self):
        """
        Max length of any entry in the options.
        """

    @abstractmethod
    def _parse_option(self, option):
        """
        Parse a single option for ColouredText.

        :param option: the option to parse
        :returns: the option parsed and converted to ColouredText.
        """

    @property
    @abstractmethod
    def options(self):
        """
        The list of options available for user selection.
        """
