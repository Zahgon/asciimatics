"""
This module implements bar chart renderers.
"""

from abc import abstractmethod, ABCMeta
from typing import Callable, List, Optional, Tuple, Union, Iterable
from asciimatics.constants import DOUBLE_LINE, SINGLE_LINE
from asciimatics.renderers.base import DynamicRenderer
from asciimatics.screen import Screen
from asciimatics.utilities import BoxTool


class _BarChartBase(DynamicRenderer, metaclass=ABCMeta):
    #: Constant to indicate no axes should be rendered.
    NONE = 0
    NO_AXIS = 0

    #: Constant to indicate just the x axis should be rendered.
    X_AXIS = 1

    #: Constant to indicate just the y axis should be rendered.
    Y_AXIS = 2

    #: Constant to indicate both axes should be rendered.
    BOTH = 3
    BOTH_AXES = 3

    def __init__(self,
                 height: int,
                 width: int,
                 functions: List[Callable],
                 char: str = "#",
                 colour: int = Screen.COLOUR_GREEN,
                 bg: int = Screen.COLOUR_BLACK,
                 gradient: Optional[List[Union[Tuple[int, int, int], Tuple[int, int]]]] = None,
                 scale: Optional[Union[float, int]] = None,
                 axes: int = Y_AXIS,
                 intervals: Optional[Union[float, int]] = None,
                 labels: bool = False,
                 border: bool = True,
                 keys: Optional[List[str]] = None,
                 gap: Optional[int] = None):
        # See children BarChart and VBarChart for argument descriptions and pydocs
        super().__init__(height, width)
        self._functions = functions
        self._char = char
        self._colours = [colour] if isinstance(colour, int) else colour
        self._bgs = [bg] if isinstance(bg, int) else bg
        self._scale = scale
        self._axes = axes
        self._intervals = intervals
        self._labels = labels
        self._border = border
        self._keys = keys
        self._gap = gap

        # Box drawing tool for border, allows user to change the border line style
        self._border_lines = BoxTool(self._canvas.unicode_aware, DOUBLE_LINE) if border else None

        # Box drawing tool for axes
        self._axes_lines = BoxTool(self._canvas.unicode_aware, SINGLE_LINE)

        # Normalize the gradient so that it is 3-tuple wide (bg is optional, if not there, set it)
        self._gradient = None
        if gradient:
            self._gradient = []
            for item in gradient:
                if len(item) == 2:
                    self._gradient.append((item[0], item[1], Screen.COLOUR_BLACK))
                elif len(item) == 3:
                    self._gradient.append(item)
                else:
                    raise ValueError("Gradients must be 2-tuple or 3-tuple in size")

    def reset(self):
        pass

    @abstractmethod
    def _render_now(self):
        """
        See DynamicRenderer for details.
        """

    @property
    def border_style(self):
        """
        The current drawing style of the border. Possible values are defined in
        :mod:`~asciimatics.constants`:

        * `ASCII_LINE` -- ASCII safe characters
        * `SINGLE_LINE` -- UNICODE based single line
        * `DOUBLE_LINE` -- UNICODE based double line

        Note that your canvas must support UNICODE style characters to use them
        """
        pass


    @property
    def axes_style(self):
        """
        The current drawing style of the axes. Possible values are defined in
        :mod:`~asciimatics.constants`:

        * `ASCII_LINE` -- ASCII safe characters
        * `SINGLE_LINE` -- UNICODE based single line

        Note that your canvas must support UNICODE style characters to use them
        """
        pass


    def _setup_chart(self) -> Tuple[int, int, int, int]:
        """
        Draws any borders and returns initial height, width, and starting X and Y.
        """
        pass


class BarChart(_BarChartBase):
    """
    Renderer to create a horizontal bar chart using the specified functions as inputs for each
    entry.  Can be used to chart distributions or for more graphical effect - e.g. to imitate a
    sound equalizer or a progress indicator.
    """

    def __init__(self,
                 height: int,
                 width: int,
                 functions: List[Callable],
                 char: str = "#",
                 colour: int = Screen.COLOUR_GREEN,
                 bg: int = Screen.COLOUR_BLACK,
                 gradient: Optional[List[Union[Tuple[int, int, int], Tuple[int, int]]]] = None,
                 scale: Optional[float] = None,
                 axes: int = _BarChartBase.Y_AXIS,
                 intervals: Optional[Union[float, int]] = None,
                 labels: bool = False,
                 border: bool = True,
                 keys: Optional[List[str]] = None,
                 gap: Optional[int] = None):
        """
        :param height: The max height of the rendered image.
        :param width: The max width of the rendered image.
        :param functions: List of functions to chart.
        :param char: Character to use for the bar. Defaults to '#'
        :param colour: Colour(s) to use for the bars.  This can be a single value or list of
            values (to cycle around for each bar). Defaults to green.
        :param bg: Background colour to use for the bars.  This can be a single value or list of
            values (to cycle around for each bar). Defaults to black.
        :param gradient: Colour gradient to use for the bars.  This is a list of tuple pairs
            specifying a threshold and a colour, or triplets to include a background colour too.
            Defaults to no gradients.
        :param scale: Maximum value for the bars.  This is used to scale the function values to
            the maximum space available.  Any value over this will be truncated when drawn.
            Defaults to the number of available characters in the chart.
        :param axes: Which axes to draw.
        :param intervals: Units for interval markers on the main axis. Defaults to none.
        :param labels: Whether to draw size indication labels on the x-axis.
        :param border: Whether to draw a border around the chart.
        :param keys: Optional keys to name each bar on the y-axis.
        :param gap: distance between bars. A value of None will auto-calculate (default).

        If the scale parameter is not specified, the maximum length of the bar is based on the
        available space. A chart with no borders, no axes, no keys or labels will have a bar
        length based solely on the width of the graph.

            * Borders use 4 characters height and 6 characters width
            * Keys use the width of the widest key plus 1
            * Labels use a height of 1
            * An X_AXIS uses a height of 1
            * A Y_AXIS uses a width of 1
        """
        # Have to have a call to super as the defaults for the class are different than the parent
        super().__init__(height,
                         width,
                         functions,
                         char,
                         colour,
                         bg,
                         gradient,
                         scale,
                         axes,
                         intervals,
                         labels,
                         border,
                         keys,
                         gap)




class VBarChart(_BarChartBase):
    """
    Renderer to create a vertical bar chart using the specified functions as inputs for each
    entry.  Can be used to chart distributions or for more graphical effect - e.g. to imitate a
    sound equalizer or a progress indicator.
    """

    def __init__(self,
                 height: int,
                 width: int,
                 functions: List[Callable],
                 char: str = "#",
                 colour: int = Screen.COLOUR_GREEN,
                 bg: int = Screen.COLOUR_BLACK,
                 gradient: Optional[List[Union[Tuple[int, int, int], Tuple[int, int]]]] = None,
                 scale: Optional[Union[float, int]] = None,
                 axes: int = _BarChartBase.X_AXIS,
                 intervals: Optional[Union[float, int]] = None,
                 labels: bool = False,
                 border: bool = True,
                 keys: Optional[List[str]] = None,
                 gap: Optional[int] = None):
        """
        :param height: The max height of the rendered image.
        :param width: The max width of the rendered image.
        :param functions: List of functions to chart.
        :param char: Character to use for the bar. Defaults to '#'
        :param colour: Colour(s) to use for the bars.  This can be a single value or list of
            values (to cycle around for each bar). Defaults to green.
        :param bg: Background colour to use for the bars.  This can be a single value or list of
            values (to cycle around for each bar). Defaults to black.
        :param gradient: Colour gradient to use for the bars.  This is a list of tuple pairs
            specifying a threshold and a colour, or triplets to include a background colour too.
            Defaults to no gradients.
        :param scale: Maximum value for the bars.  This is used to scale the function values to
            the maximum space available.  Any value over this will be truncated when drawn.
            Defaults to the number of available characters in the chart.
        :param axes: Which axes to draw.
        :param intervals: Units for interval markers on the main axis. Defaults to none.
        :param labels: Whether to draw size indication labels on the y-axis.
        :param border: Whether to draw a border around the chart.
        :param keys: Optional keys to name each bar on the x-axis.
        :param gap: distance between bars. A value of None will auto-calculate (default). Minimum
            value when auto-calculated is 1, for no gaps specify 0.

        If the scale parameter is not specified, the maximum length of the bar is based on the
        available space. A chart with no borders, no axes, no keys or labels will have a bar
        height based solely on the width of the graph.

            * Borders use 4 characters height and 6 characters width
            * Keys use a height of 1
            * Labels vertical bar chart use the width of the widest label plus 1 (label values
              depend on the scale of the chart)
            * An X_AXIS uses a height of 1
            * A Y_AXIS uses a width of 1
        """
        super().__init__(height,
                         width,
                         functions,
                         char,
                         colour,
                         bg,
                         gradient,
                         scale,
                         axes,
                         intervals,
                         labels,
                         border,
                         keys,
                         gap)


