"""
This module allows you to create interactive text user interfaces.  For more details see
http://asciimatics.readthedocs.io/en/latest/widgets.html
"""
from abc import ABCMeta, abstractmethod
from typing import Callable, Optional, Tuple, Any, List
from logging import getLogger
from wcwidth import wcswidth
from asciimatics.screen import Screen
from asciimatics.widgets.utilities import _split_text
from asciimatics.event import MouseEvent, Event
from asciimatics.widgets.frame import Frame

# Logging
logger = getLogger(__name__)


class Widget(metaclass=ABCMeta):
    """
    A Widget is a re-usable component that can be used to create a simple GUI.
    """

    #: Widgets with this constant for the required height will be re-sized to
    #: fit the available vertical space in the Layout.
    FILL_FRAME = -135792468

    #: Widgets with this constant for the required height will be re-sized to
    #: fit the maximum space used by any other column in the Layout.
    FILL_COLUMN = -135792467

    __slots__ = [
        "_name",
        "_label",
        "_frame",
        "_value",
        "_has_focus",
        "_x",
        "_y",
        "_h",
        "_w",
        "_offset",
        "_display_label",
        "_is_tab_stop",
        "_is_disabled",
        "_is_valid",
        "_custom_colour",
        "_on_focus",
        "_on_blur",
        "string_len",
        "_readonly"
    ]

    def __init__(self,
                 name: Optional[str],
                 tab_stop: bool = True,
                 disabled: bool = False,
                 on_focus: Optional[Callable] = None,
                 on_blur: Optional[Callable] = None):
        """
        :param name: The name of this Widget.
        :param tab_stop: Whether this widget should take focus or not when tabbing around the Frame.
        :param disabled: Whether this Widget should be disabled or not.
        :param on_focus: Optional callback whenever this widget gets the focus.
        :param on_blur: Optional callback whenever this widget loses the focus.
        """
        super().__init__()
        # Internal properties
        self._name = name
        self._label: Optional[str] = None
        self._frame: Optional[Frame] = None
        self._value: Any = None
        self._has_focus = False
        self._x = self._y = 0
        self._w = self._h = 0
        self._offset = 0
        self._display_label: Optional[List[str]] = None
        self._is_tab_stop = tab_stop
        self._is_disabled = disabled
        self._is_valid = True
        self._custom_colour: Optional[str] = None
        self._on_focus = on_focus
        self._on_blur = on_blur
        self._readonly = False

        # Helper function to optimise string length calculations - default for now and pick
        # the optimal version when we know whether we need unicode support or not.
        self.string_len = wcswidth

    @property
    def frame(self) -> Optional[Frame]:
        """
        The Frame that contains this Widget.
        """
        pass

    @property
    def is_valid(self) -> bool:
        """
        Whether this widget has passed its data validation or not.
        """
        pass

    @property
    def is_tab_stop(self) -> bool:
        """
        Whether this widget is a valid tab stop for keyboard navigation.
        """
        pass

    @property
    def is_visible(self) -> bool:
        """
        Whether this widget is visible on the Canvas or not.
        """
        pass

    @property
    def disabled(self) -> bool:
        """
        Whether this widget is disabled or not.
        """
        pass


    @property
    def custom_colour(self) -> Optional[str]:
        """
        A custom colour to use instead of the normal calculated one when drawing this widget.

        This must be a key name from the palette dictionary.
        """
        pass


    @property
    def frame_update_count(self) -> int:
        """
        The number of frames before this Widget should be updated.
        """
        pass

    @property
    def width(self) -> int:
        """
        The width of this Widget (excluding any labels).

        Only valid after the Frame has been fixed in place.
        """
        pass

    def register_frame(self, frame: Frame):
        """
        Register the Frame that owns this Widget.

        :param frame: The owning Frame.
        """
        pass

    def set_layout(self, x: int, y: int, offset: int, w: int, h: int):
        """
        Set the size and position of the Widget.

        This should not be called directly.  It is used by the :py:obj:`.Layout` class to arrange
        all widgets within the Frame.

        :param x: The x position of the widget.
        :param y: The y position of the widget.
        :param offset: The allowed label size for the widget.
        :param w: The width of the widget.
        :param h: The height of the widget.
        """
        pass

    def get_location(self) -> Tuple[int, int]:
        """
        Return the absolute location of this widget on the Screen, taking into account the
        current state of the Frame that is displaying it and any label offsets of the Widget.

        :returns: A tuple of the form (<X coordinate>, <Y coordinate>).
        """
        assert self._frame is not None
        origin = self._frame.canvas.origin
        return (self._x + origin[0] + self._offset, self._y + origin[1] - self._frame.canvas.start_line)

    def focus(self):
        """
        Call this to give this Widget the input focus.
        """
        pass

    def is_mouse_over(self, event: MouseEvent, include_label: bool = True, width_modifier: int = 0):
        """
        Check if the specified mouse event is over this widget.

        :param event: The MouseEvent to check.
        :param include_label: Include space reserved for the label when checking.
        :param width_modifier: Adjustment to width (e.g. for scroll bars).
        :returns: True if the mouse is over the active parts of the widget.
        """
        pass

    def blur(self):
        """
        Call this to take the input focus from this Widget.
        """
        pass

    def _draw_label(self):
        """
        Draw the label for this widget if needed.
        """
        pass

    def _draw_cursor(self, char: str, frame_no: int, x: int, y: int):
        """
        Draw a flashing cursor for this widget.

        :param char: The character to use for the cursor (when not a block)
        :param frame_no: The current frame number.
        :param x: The x coordinate for the cursor.
        :param y: The y coordinate for the cursor.
        """
        pass

    def _pick_palette_key(self,
                          palette_name: str,
                          selected: Optional[bool] = False,
                          allow_input_state: bool = True) -> str:
        """
        Pick the rendering colour for a widget based on the current state.

        :param palette_name: The stem name for the widget - e.g. "button".
        :param selected: Whether this item is selected or not.
        :param allow_input_state: Whether to allow input state (e.g. focus) to affect result.
        :returns: A colour palette key to be used.
        """
        pass

    def _pick_colours(self,
                      palette_name: str,
                      selected: Optional[bool] = False) -> Tuple[Optional[int], Optional[int], Optional[int]]:
        """
        Pick the rendering colour for a widget based on the current state.

        :param palette_name: The stem name for the widget - e.g. "button".
        :param selected: Whether this item is selected or not.
        :returns: A colour tuple (fg, attr, background) to be used.
        """
        pass

    @abstractmethod
    def update(self, frame_no: int):
        """
        The update method is called whenever this widget needs to redraw itself.

        :param frame_no: The frame number for this screen update.
        """

    @abstractmethod
    def reset(self):
        """
        The reset method is called whenever the widget needs to go back to its
        default (initially created) state.
        """

    @abstractmethod
    def process_event(self, event: Optional[Event]) -> Optional[Event]:
        """
        Process any input event.

        :param event: The event that was triggered.
        :returns: None if the Effect processed the event, else the original event.
        """

    @property
    def label(self) -> Optional[str]:
        """
        The label for this widget.  Can be `None`.
        """
        pass

    @property
    def name(self) -> Optional[str]:
        """
        The name for this widget (for reference in the persistent data).  Can
        be `None`.
        """
        pass

    @property
    @abstractmethod
    def value(self) -> Any:
        """
        The value to return for this widget based on the user's input.
        """

    @value.setter
    @abstractmethod
    def value(self, new_value: Any):
        """
        The value to return for this widget based on the user's input.
        """

    @abstractmethod
    def required_height(self, offset, width):
        """
        Calculate the minimum required height for this widget.

        :param offset: The allowed width for any labels.
        :param width: The total width of the widget, including labels.
        """
