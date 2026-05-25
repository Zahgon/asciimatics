"""This module implements the widget for a multiple column list box"""
from __future__ import annotations
from re import match as re_match
from itertools import zip_longest
from typing import TYPE_CHECKING, Callable, List, Optional, Tuple, Union
from asciimatics.strings import ColouredText
from asciimatics.widgets.utilities import _enforce_width_ext
from asciimatics.widgets.baselistbox import _BaseListBox
if TYPE_CHECKING:
    from asciimatics.parsers import Parser


class MultiColumnListBox(_BaseListBox):
    """
    A MultiColumnListBox is a widget for displaying tabular data.

    It displays a list of related data in columns, from which the user can select a line.
    """

    def __init__(self,
                 height: int,
                 columns: List[Union[int, str]],
                 options: List[Tuple[List[str], int]],
                 titles: Optional[List[str]] = None,
                 label: Optional[str] = None,
                 name: Optional[str] = None,
                 add_scroll_bar: bool = False,
                 parser: Optional[Parser] = None,
                 on_change: Optional[Callable] = None,
                 on_select: Optional[Callable] = None,
                 space_delimiter: str = ' '):
        """
        :param height: The required number of input lines for this ListBox.
        :param columns: A list of widths and alignments for each column.
        :param options: The options for each row in the widget.
        :param titles: Optional list of titles for each column.  Must match the length of
            `columns`.
        :param label: An optional label for the widget.
        :param name: The name for the ListBox.
        :param add_scroll_bar: Whether to add optional scrollbar for large lists.
        :param parser: Optional parser to colour options and titles text.
        :param on_change: Optional function to call when selection changes.
        :param on_select: Optional function to call when the user actually selects an entry from
        :param space_delimiter: Optional parameter to define the delimiter between columns.
            The default value is blank space.

        The `columns` parameter is a list of integers or strings.  If it is an integer, this is
        the absolute width of the column in characters.  If it is a string, it must be of the
        format "[<align>]<width>[%]" where:

        * <align> is the alignment string ("<" = left, ">" = right, "^" = centre)
        * <width> is the width in characters
        * % is an optional qualifier that says the number is a percentage of the width of the
          widget.

        Column widths need to encompass any space required between columns, so for example, if
        your column is 5 characters, allow 6 for an extra space at the end.  It is not possible
        to do this when you have a right-justified column next to a left-justified column, so
        this widget will automatically space them for you.

        An integer value of 0 is interpreted to be use whatever space is left available after the
        rest of the columns have been calculated.  There must be only one of these columns.

        The number of columns is for this widget is determined from the number of entries in the
        `columns` parameter.  The `options` list is then a list of tuples of the form
        ([val1, val2, ... , valn], index).  For example, this data provides 2 rows for a 3 column
        widget:

            options=[(["One", "row", "here"], 1), (["Second", "row", "here"], 2)]

        The options list may be None and then can be set later using the `options` property on
        this widget.
        """
        if titles is not None and parser is not None:
            new_titles: Optional[List[Union[ColouredText, str]]] = [ColouredText(x, parser) for x in titles]
        else:
            new_titles = list(titles) if titles else None
        super().__init__(height,
                         options,
                         titles=new_titles,
                         label=label,
                         name=name,
                         parser=parser,
                         on_change=on_change,
                         on_select=on_select)
        self._columns: list[Union[int, float]] = []
        self._align = []
        self._spacing = []
        self._add_scroll_bar = add_scroll_bar
        self._space_delimiter = space_delimiter
        for i, column in enumerate(columns):
            if isinstance(column, int):
                self._columns.append(column)
                self._align.append("<")
            else:
                match = re_match(r"([<>^]?)(\d+)([%]?)", column)
                assert match
                self._columns.append(float(match.group(2)) / 100 if match.group(3) else int(match.group(2)))
                self._align.append(match.group(1) if match.group(1) else "<")
            if space_delimiter == ' ':
                self._spacing.append(1 if i > 0 and self._align[i] == "<" and self._align[i -
                                                                                          1] == ">" else 0)
            else:
                self._spacing.append(1 if i > 0 else 0)

    def _get_width(self, width: Union[float, int], max_width: int) -> int:
        """
        Helper function to figure out the actual column width from the various options.

        :param width: The size of column requested
        :param max_width: The maximum width allowed for this widget.
        :return: the integer width of the column in characters
        """
        pass




    def _max_len(self) -> int:
        """
        Max length of any entry in the options.
        """
        pass

    def _parse_option(self, option: List[str]) -> List[ColouredText]:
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

        This is a list of tuples ([<col 1 string>, ..., <col n string>], <internal value>).
        """
        pass

