"""This module defines a file browser selection"""
from __future__ import annotations
from re import compile as re_compile
import os
import unicodedata
from typing import Callable, Optional
from asciimatics.utilities import readable_timestamp, readable_mem
from asciimatics.widgets.multicolumnlistbox import MultiColumnListBox


class FileBrowser(MultiColumnListBox):
    """
    A FileBrowser is a widget for finding a file on the local disk.
    """

    def __init__(self,
                 height: int,
                 root: str,
                 name: Optional[str] = None,
                 on_select: Optional[Callable] = None,
                 on_change: Optional[Callable] = None,
                 file_filter: Optional[str] = None):
        r"""
        :param height: The desired height for this widget.
        :param root: The starting root directory to display in the widget.
        :param name: The name of this widget.
        :param on_select: Optional function that gets called when user selects a file (by pressing
            enter or double-clicking).
        :param on_change: Optional function that gets called on any movement of the selection.
        :param file_filter: Optional RegEx string that can be passed in to filter the files to be displayed.

        Most people will want to use a filter to finx files with a particular extension.  In this case,
        you must use a regex that matches to the end of the line - e.g. use ".*\.txt$" to find files ending
        with ".txt".  This ensures that you don't accidentally pick up files containing the filter.
        """
        super().__init__(height, [0, ">8", ">14"], [],
                         titles=["Filename", "Size", "Last modified"],
                         name=name,
                         on_select=self._on_selection,
                         on_change=on_change)

        # Remember the on_select handler for external notification.  This allows us to wrap the
        # normal on_select notification with a function that will open new sub-directories as
        # needed.
        self._external_notification = on_select
        self._root = root
        self._in_update = False
        self._initialized = False
        self._file_filter = None if file_filter is None else re_compile(file_filter)


    def _on_selection(self):
        """
        Internal function to handle directory traversal or bubble notifications up to user of the
        Widget as needed.
        """
        pass


    def _populate_list(self, value: str):
        """
        Populate the current multi-column list with the contents of the selected directory.

        :param value: The new value to use.
        """
        pass
