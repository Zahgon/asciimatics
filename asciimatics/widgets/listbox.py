"""This module implements the listbox widget"""
from __future__ import annotations
from typing import TYPE_CHECKING, Any, Callable, List, Optional, Tuple, Union
from asciimatics.strings import ColouredText
from asciimatics.widgets.utilities import _enforce_width_ext
from asciimatics.widgets.baselistbox import _BaseListBox
if TYPE_CHECKING:
    from asciimatics.parsers import Parser


class ListBox(_BaseListBox):
    """
    A ListBox is a widget that displays a list from which the user can select one option.
    """

    def __init__(self,
                 height: int,
                 options: List[Union[Tuple[str, int], Any]],
                 centre: bool = False,
                 label: Optional[str] = None,
                 name: Optional[str] = None,
                 add_scroll_bar: bool = False,
                 parser: Optional[Parser] = None,
                 on_change: Optional[Callable] = None,
                 on_select: Optional[Callable] = None,
                 validator: Optional[Callable] = None):
        """
        :param height: The required number of input lines for this ListBox.
        :param options: The options for each row in the widget.
        :param centre: Whether to centre the selected line in the list.
        :param label: An optional label for the widget.
        :param name: The name for the ListBox.
        :param parser: Optional parser to colour text.
        :param on_change: Optional function to call when selection changes.
        :param on_select: Optional function to call when the user actually selects an entry from
        :param validator: Optional function to validate selection for this widget.

        The `options` are a list of tuples, where the first value is the string to be displayed
        to the user and the second is an interval value to identify the entry to the program.
        For example:

            options=[("First option", 1), ("Second option", 2)]
        """
        super().__init__(height,
                         options,
                         label=label,
                         name=name,
                         parser=parser,
                         on_change=on_change,
                         on_select=on_select,
                         validator=validator)
        self._centre = centre
        self._add_scroll_bar = add_scroll_bar



    def _max_len(self) -> int:
        """
        Max length of any entry in the options.
        """
        pass

    def _parse_option(self, option: str) -> ColouredText:
        """
        Parse a single option for ColouredText.

        :param option: the option to parse
        :returns: the option parsed and converted to ColouredText.
        """
        pass

    @property
    def options(self):
        """
        The list of options available for user selection

        This is a list of tuples (<human readable string>, <internal value>).
        """
        pass

