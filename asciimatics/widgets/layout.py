"""This module implements the displaying of widgets appropriately"""
from __future__ import annotations
from logging import getLogger
from dataclasses import dataclass, field
from typing import TYPE_CHECKING, List, Optional, Tuple, Any
from wcwidth import wcswidth
from asciimatics.event import KeyboardEvent, MouseEvent, Event
from asciimatics.exceptions import Highlander, InvalidFields
from asciimatics.screen import Screen
from asciimatics.widgets.utilities import _euclidian_distance
from asciimatics.widgets.widget import Widget
if TYPE_CHECKING:
    from asciimatics.widgets.frame import Frame

# Logging
logger = getLogger(__name__)


class Layout():
    """
    Widget layout handler.

    All Widgets must be contained within a Layout within a Frame.The Layout class is responsible
    for deciding the exact size and location of the widgets.  The logic uses similar ideas as
    used in modern web frameworks and is as follows.

    1.  The Frame owns one or more Layouts.  The Layouts stack one above each other when
        displayed - i.e. the first Layout in the Frame is above the second, etc.
    2.  Each Layout defines the horizontal constraints by defining columns as a percentage of the
        full canvas width.
    3.  The Widgets are assigned a column within the Layout that owns them.
    4.  The Layout then decides the exact size and location to make the
        Widget best fit the canvas as constrained by the above.
    """

    __slots__ = [
        "_column_sizes",
        "_columns",
        "_frame",
        "_has_focus",
        "_live_col",
        "_live_widget",
        "_fill_frame",
        "_gutter"
    ]

    def __init__(self, columns: List[int], fill_frame: bool = False, gutter: int = 0):
        """
        :param columns: A list of numbers specifying the width of each column in this layout.
        :param fill_frame: Whether this Layout should attempt to fill the rest of the Frame.
            Defaults to False.
        :param gutter: gutter space between columns specified in characters, defaults to 0

        The Layout will automatically normalize the units used for the columns, e.g. converting
        [2, 6, 2] to [20%, 60%, 20%] of the available canvas.
        """
        total_size = sum(columns)
        self._column_sizes = [x / total_size for x in columns]
        self._columns: list[list[Widget]] = [[] for _ in columns]
        self._frame: Optional[Frame] = None
        self._has_focus = False
        self._live_col = 0
        self._live_widget = -1
        self._fill_frame = fill_frame
        self._gutter = gutter

    @property
    def fill_frame(self) -> bool:
        """
        Whether this Layout is variable height or not.
        """
        pass

    @property
    def frame_update_count(self) -> int:
        """
        The number of frames before this Layout should be updated.
        """
        pass

    def register_frame(self, frame: Frame):
        """
        Register the Frame that owns this Widget.

        :param frame: The owning Frame.
        """
        pass

    def add_widget(self, widget: Widget, column: int = 0) -> Widget:
        """
        Add a widget to this Layout.

        If you are adding this Widget to the Layout dynamically after starting to play the Scene,
        don't forget to ensure that the value is explicitly set before the next update.

        :param widget: The widget to be added.
        :param column: The column within the widget for this widget.  Defaults to zero.

        :returns: The passed in widget (so you can store a reference if needed).
        """
        pass

    def clear_widgets(self):
        """
        Clear all widgets from this Layout.

        This method allows users of the Layout to dynamically recreate a new Layout.  After calling
        this method, you can add new widgetsback into the Layout and then need to call `fix` to
        force the Frame to recalculate the resulting new overall layout.
        """
        pass

    def focus(self,
              force_first: bool = False,
              force_last: bool = False,
              force_column: Optional[int] = None,
              force_widget: Optional[int] = None):
        """
        Call this to give this Layout the input focus.

        :param force_first: Optional parameter to force focus to first widget.
        :param force_last: Optional parameter to force focus to last widget.
        :param force_column: Optional parameter to mandate the new column index.
        :param force_widget: Optional parameter to mandate the new widget index.

        The force_column and force_widget parameters must both be set together or they will
        otherwise be ignored.

        :raises IndexError: if a force option specifies a bad column or widget, or if the whole
            Layout is readonly.
        """
        pass

    def blur(self):
        """
        Call this to take the input focus from this Layout.
        """
        pass

    def fix(self, start_x: int, start_y: int, max_width: int, max_height: int) -> int:
        """
        Fix the location and size of all the Widgets in this Layout.

        :param start_x: The start column for the Layout.
        :param start_y: The start line for the Layout.
        :param max_width: Max width to allow this layout.
        :param max_height: Max height to allow this layout.
        :returns: The next line to be used for any further Layouts.
        """
        pass

    def get_current_widget(self) -> Optional[Widget]:
        """
        Return the current widget with the focus, or None if there isn't one.
        """
        pass

    def get_nearest_widget(self, target_widget: Widget, direction: int) -> Optional[Tuple[Widget, int, int]]:
        """
        Find the nearest enabled widget to the specified target widget, bearing in mind direction of travel.

        Direction of travel is defined to be the movement from current Layout to next.  This is important
        for the case where we wrap back to the beginning or end of the Layouts - and so should still only
        look for the widgets nearest the top/bottom (depending on direction of travel).

        This function may return None if there is no match (e.g. all widgets are disabled).

        :param target_widget: the target widget to match.
        :param direction: The direction of travel across Layouts.
        """
        pass

    def _find_nearest_horizontal_widget(self, direction: int):
        """
        Find the nearest widget to the left or right of the current widget with the focus.

        :param direction: The direction to move through the columns.
        """
        pass

    def _find_next_widget(self, direction: int, stay_in_col: bool = False):
        """
        Find the next widget to get the focus, following TAB logic

        :param direction: The direction to move through the widgets.
        :param stay_in_col: Whether to limit search to current column.  (Used for up/down in columns).
        """
        pass

    def _update_focus(self, column: int, widget: int, set_focus: bool = True):
        """
        Helper function to move focus if new state matches the passed in state.

        :param column: Old index of column with focus.
        :param widget: Old index of widget with focus.
        :param set_focus: Whether to set a new focus or not.
        """
        pass

    def process_event(self, event: Optional[Event], hover_focus: bool) -> Optional[Event]:
        """
        Process any input event.

        :param event: The event that was triggered.
        :param hover_focus: Whether to trigger focus change on mouse moves.
        :returns: None if the Effect processed the event, else the original event.
        """
        pass

    def update(self, frame_no: int):
        """
        Redraw the widgets inside this Layout.

        :param frame_no: The current frame to be drawn.
        """
        pass

    def save(self, validate: bool):
        """
        Save the current values in all the widgets back to the persistent data storage.

        :param validate: whether to validate the saved data or not.
        :raises: InvalidFields if any invalid data is found.
        """
        pass

    def find_widget(self, name: str) -> Optional[Widget]:
        """
        Look for a widget with a specified name.

        :param name: The name to search for.

        :returns: The widget that matches or None if one couldn't be found.
        """
        pass

    def update_widgets(self, new_frame: Optional[Frame] = None):
        """
        Reset the values for any Widgets in this Layout based on the current Frame data store.

        :param new_frame: optional old Frame - used when cloning scenes.
        """
        pass

    def reset(self):
        """
        Reset this Layout and the Widgets it contains.
        """
        pass

    def enable(self, columns: Optional[List[int]] = None):
        """
        Enable all widgets in the specified columns of  this Layout.

        :param columns: The list of columns to enable.  Defaults to all columns.
        """
        pass

    def disable(self, columns: Optional[List[int]] = None):
        """
        Disable all widgets in the specified columns of  this Layout.

        :param columns: The list of columns to disable.  Defaults to all columns.
        """
        pass
