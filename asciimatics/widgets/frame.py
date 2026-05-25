"""This module defines a class to display widgets"""
from __future__ import annotations
from copy import copy, deepcopy
from logging import getLogger
from typing import TYPE_CHECKING, Callable, Optional, Tuple, Any
from wcwidth import wcswidth
from asciimatics.effects import Effect
from asciimatics.event import KeyboardEvent, MouseEvent, Event
from asciimatics.exceptions import Highlander, InvalidFields
from asciimatics.screen import Screen, Canvas
from asciimatics.utilities import BoxTool
from asciimatics.widgets.scrollbar import _ScrollBar
from asciimatics.widgets.utilities import THEMES
if TYPE_CHECKING:
    from asciimatics.scene import Scene
    from asciimatics.widgets.layout import Layout
    from asciimatics.widgets.widget import Widget

# Logging
logger = getLogger(__name__)


class _BorderManager:

    def __init__(self, frame: "Frame", has_border: bool, can_scroll: bool):
        """
        Helper class to manage the border and scroll bar attached to a frame.
        Allows for different character to be used in the border and the
        changes in sizing requirements with borders on and off with scroll
        bars on and off.

        :param frame: frame being manager
        :param has_border: True if the frame has a border
        :param can_scroll: True if the frame has a scroll bar
        """
        self._frame = frame
        self.has_border = has_border
        self.scroll_bar = None
        self.box = BoxTool(frame.canvas.unicode_aware)
        if can_scroll:
            scroll_y = 2
            scroll_height = frame.canvas.height - 4
            if not has_border:
                scroll_height = frame.canvas.height - 2
                scroll_y = 1

            self.scroll_bar = _ScrollBar(frame.canvas,
                                         frame.palette,
                                         frame.canvas.width - 1,
                                         scroll_y,
                                         scroll_height,
                                         frame.get_scroll_pos,
                                         frame.set_scroll_pos,
                                         absolute=True)

        # Optimization for non-unicode displays to avoid slow unicode calls.
        self.string_len = wcswidth if frame._canvas.unicode_aware else len


    def get_rectangle(self) -> Tuple[int, int, int, int]:
        """
        Returns the bounding box defined by the usable space left after
        borders and/or scroll bars are accounted for.

        :returns: Tuple containing, x, y, height and width of bounding box
        """
        pass

    def draw(self):
        """
        Draws the border and/or scroll bars onto the frame managed by this
        object.
        """
        pass


class Frame(Effect):
    """
    A Frame is a special Effect for controlling and displaying Widgets.

    It is similar to a window as used in native GUI applications.  Widgets are text UI elements
    that can be used to create an interactive application within your Frame.
    """

    #: Colour palette for the widgets within the Frame.  Each entry should be
    #: a 3-tuple of (foreground colour, attribute, background colour).
    palette: dict[str, tuple[Optional[int], Optional[int], Optional[int]]] = {}

    def __init__(self,
                 screen: Screen,
                 height: int,
                 width: int,
                 data: Optional[Any] = None,
                 on_load: Optional[Callable] = None,
                 has_border: bool = True,
                 hover_focus: bool = False,
                 name: Optional[str] = None,
                 title: Optional[str] = None,
                 x: Optional[int] = None,
                 y: Optional[int] = None,
                 has_shadow: bool = False,
                 reduce_cpu: bool = False,
                 is_modal: bool = False,
                 can_scroll: bool = True):
        """
        :param screen: The Screen that owns this Frame.
        :param width: The desired width of the Frame.
        :param height: The desired height of the Frame.
        :param data: optional data dict to initialize any widgets in the frame.
        :param on_load: optional function to call whenever the Frame reloads.
        :param has_border: Whether the frame has a border box. Defaults to True.
        :param hover_focus: Whether hovering a mouse over a widget (i.e. mouse move events)
            should change the input focus.  Defaults to false.
        :param name: Optional name to identify this Frame.  This is used to reset data as needed
            from on old copy after the screen resizes.
        :param title: Optional title to display if has_border is True.
        :param x: Optional x position for the top left corner of the Frame.
        :param y: Optional y position for the top left corner of the Frame.
        :param has_shadow: Optional flag to indicate if this Frame should have a shadow when
            drawn.
        :param reduce_cpu: Whether to minimize CPU usage (for use on low spec systems).
        :param is_modal: Whether this Frame is "modal" - i.e. will stop all other Effects from
            receiving input events.
        :param can_scroll: Whether a scrollbar should be available on the border, or not.
        """
        super().__init__(screen)
        self._focus = 0
        self._max_height = 0
        self._layouts: list[Layout] = []
        self._effects: list[Effect] = []
        self._canvas = Canvas(screen, height, width, x, y)
        self._data: dict[str, Any] = {}
        self._on_load = on_load
        self._hover_focus = hover_focus
        self._initial_data = data if data else {}
        self._title = ""
        self.title = title if title is not None else ""  # Use property to re-format text as required.
        self._has_shadow = has_shadow
        self._reduce_cpu = reduce_cpu
        self._is_modal = is_modal
        self._has_focus = False
        self._border_mgr = _BorderManager(self, has_border, can_scroll)

        # A unique name is needed for cloning.  Try our best to get one!
        self._name = title if name is None else name

        # Flag to catch recursive calls inside the data setting.  This is
        # typically caused by callbacks subsequently trying to re-use functions.
        self._in_call = False

        # Now set up any passed data - use the public property to trigger any
        # necessary updates.
        self.data = deepcopy(self._initial_data)

        # Ensure that we have the default palette in place
        self._theme = ""
        self.set_theme("default")

    def get_scroll_pos(self) -> float:
        """
        Get current position for scroll bar.
        """
        pass

    def set_scroll_pos(self, pos: float):
        """
        Set current position for scroll bar.
        """
        pass

    def add_layout(self, layout: Layout):
        """
        Add a Layout to the Frame.

        :param layout: The Layout to be added.
        """
        pass

    def add_effect(self, effect: Effect):
        """
        Add an Effect to the Frame.

        :param effect: The Effect to be added.
        """
        pass

    def fix(self):
        """
        Fix the layouts and calculate the locations of all the widgets.

        This function should be called once all Layouts have been added to the Frame and all
        widgets added to the Layouts.
        """
        pass

    def _clear(self):
        """
        Clear the current canvas.
        """
        pass


    def set_theme(self, theme: str):
        """
        Pick a palette from the list of supported THEMES.

        :param theme: The name of the theme to set.
        """
        pass

    @property
    def title(self) -> str:
        """
        Title for this Frame.
        """
        pass


    @property
    def data(self):
        """
        Data dictionary containing values from the contained widgets.
        """
        pass




    @property
    def canvas(self) -> Canvas:
        """
        The Canvas that backs this Frame.
        """
        pass

    @property
    def focussed_widget(self) -> Optional[Widget]:
        """
        The widget that currently has the focus within this Frame.
        """
        pass

    @property
    def frame_update_count(self) -> int:
        """
        The number of frames before this Effect should be updated.
        """
        pass

    @property
    def reduce_cpu(self) -> bool:
        """
        Whether this Frame should try to optimize refreshes to reduce CPU.
        """
        pass

    @property
    def border_box(self):
        """
        Instance of :class:`~asciimatics.utilities.BoxTool` that specifies the characters used to
        draw the border to this frame. You can change the border character style by modifying the
        :attr:`style` property on this object. Allowed styles are defined in
        :mod:`~asciimatics.constants`.

        """
        pass

    def find_widget(self, name: str) -> Optional[Widget]:
        """
        Look for a widget with a specified name.

        :param name: The name to search for.

        :returns: The widget that matches or None if one couldn't be found.
        """
        pass

    def clone(self, _: Screen, scene: Scene):
        """
        Create a clone of this Frame into a new Screen.

        :param _: ignored.
        :param scene: The new Scene object to clone into.
        """
        pass


    def save(self, validate: bool = False):
        """
        Save the current values in all the widgets back to the persistent data storage.

        :param validate: Whether to validate the data before saving.

        Calling this while setting the `data` field (e.g. in a widget callback) will have no
        effect.

        When validating data, it can throw an Exception for any
        """
        pass

    def blur(self):
        """
        Blur this Frame.
        """
        pass

    def switch_focus(self, layout: Optional[Layout], column: int, widget: int):
        """
        Switch focus to the specified widget.

        :param layout: The layout that owns the widget.
        :param column: The column the widget is in.
        :param widget: The index of the widget to take the focus.
        """
        pass

    def move_to(self, x: int, y: int, h: int):
        """
        Make the specified location visible.  This is typically used by a widget to scroll the
        canvas such that it is visible.

        :param x: The x location to make visible.
        :param y: The y location to make visible.
        :param h: The height of the location to make visible.
        """
        pass

    def rebase_event(self, event: Optional[Event]) -> Optional[Event]:
        """
        Rebase the coordinates of the passed event to frame-relative coordinates.

        :param event: The event to be rebased.
        :returns: A new event object appropriately re-based.
        """
        pass



    def _switch_to_nearest_vertical_widget(self, direction: int):
        """
        Find the nearest widget above or below the current widget with the focus.

        This should only be called by the Frame when normal Layout navigation fails and so this needs to find
        the nearest widget in the next available Layout.  It will not search the existing Layout for a closer
        match.

        :param direction: The direction to move through the Layouts.
        """
        pass


