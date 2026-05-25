"""
This module provides `Paths` to create animation effects with Sprites.  For more details see
http://asciimatics.readthedocs.io/en/latest/animation.html
"""

from __future__ import annotations
from abc import ABCMeta, abstractmethod
from typing import TYPE_CHECKING, List, Tuple, Optional
if TYPE_CHECKING:
    from asciimatics.event import Event
    from asciimatics.screen import Screen


def _spline(t: float, p0: float, p1: float, p2: float, p3: float) -> float:
    """
    Catmull-Rom cubic spline to interpolate 4 given points.

    :param t: Time index through the spline (must be 0-1).
    :param p0: The previous point in the curve (for continuity).
    :param p1: The first point to interpolate.
    :param p2: The second point to interpolate.
    :param p3: The last point to interpolate.
    """
    pass


class _AbstractPath(metaclass=ABCMeta):
    """
    Class to represent the motion of a Sprite.

    The Screen will reset() the Path before iterating through each position
    using next_pos() and checking whether it has reached the end using
    is_finished().
    """

    def __init__(self):
        """
        To define a Path, use the methods to jump to a location, wait or move
        between points.
        """
        self._steps = []
        self._index = 0
        self._rec_x = 0
        self._rec_y = 0

    @abstractmethod
    def reset(self):
        """
        Reset the Path for use next time.
        """

    @abstractmethod
    def next_pos(self) -> Tuple[int, int]:
        """
        :return: The next position tuple (x, y) for the Sprite on this path.
        """

    @abstractmethod
    def is_finished(self) -> bool:
        """
        :return: Whether this path has got to the end.
        """


class Path(_AbstractPath):
    """
    Class to record and play back the motion of a Sprite.

    The Screen will reset() the Path before iterating through each position
    using next_pos() and checking whether it has reached the end using
    is_finished().
    """

    def __init__(self):
        """
        To define a Path, use the methods to jump to a location, wait or move
        between points.
        """
        super().__init__()
        self._steps: list[tuple[int, int]] = []
        self._rec_x = 0
        self._rec_y = 0
        self.reset()

    def reset(self):
        """
        Reset the Path for use next time.
        """
        pass

    def next_pos(self) -> Tuple[int, int]:
        """
        :return: The next position tuple (x, y) for the Sprite on this path.
        """
        pass

    def is_finished(self) -> bool:
        """
        :return: Whether this path has got to the end.
        """
        pass

    def _add_step(self, pos: Tuple[int, int]):
        """
        Add a step to the end of the current recorded path.

        :param pos: The position tuple (x, y) to add to the list.
        """
        pass

    def wait(self, delay: int):
        """
        Wait at the current location for the specified number of iterations.

        :param delay: The time to wait (in animation frames).
        """
        pass

    def jump_to(self, x: int, y: int):
        """
        Jump straight to the newly specified location - i.e. teleport there and
        don't create a path to get there.

        :param x:  X coord for the end position.
        :param y: Y coord for the end position.
        """
        pass

    def move_straight_to(self, x: int, y: int, steps: int):
        """
        Move straight to the newly specified location - i.e. create a straight
        line Path from the current location to the specified point.

        :param x:  X coord for the end position.
        :param y: Y coord for the end position.
        :param steps: How many steps to take for the move.
        """
        pass

    def move_round_to(self, points: List[Tuple[int, int]], steps: int):
        """
        Follow a path pre-defined by a set of at least 4 points.  This Path will
        interpolate the points into a curve and follow that curve.

        :param points: The list of points that defines the path.
        :param steps: The number of steps to take to follow the path.
        """
        pass


class DynamicPath(_AbstractPath, metaclass=ABCMeta):
    """
    Class to create a dynamic path that reacts to events

    The Screen will reset() the Path before iterating through each position
    using next_pos() and checking whether it has reached the end using
    is_finished().
    """

    def __init__(self, screen: Screen, x: int, y: int):
        """
        To implement a DynamicPath, override the :py:meth:`.process_event()`
        method to react to any user input.
        """
        super().__init__()
        self._screen = screen
        self._x = self._start_x = x
        self._y = self._start_y = y
        self.reset()

    def reset(self):
        """
        Reset the Path for use next time.
        """
        pass

    def next_pos(self) -> Tuple[int, int]:
        """
        :return: The next position tuple (x, y) for the Sprite on this path.
        """
        pass

    def is_finished(self) -> bool:
        """
        :return: Whether this path has got to the end.
        """
        pass

    @abstractmethod
    def process_event(self, event: Event) -> Optional[Event]:
        """
        Process any mouse event.

        :param event: The event that was triggered.
        :returns: None if the Effect processed the event, else the original
                  event.
        """
