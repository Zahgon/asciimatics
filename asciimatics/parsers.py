"""
This module provides parsers to create ColouredText objects from embedded control strings.
"""

import re
from abc import ABCMeta, abstractmethod
from logging import getLogger
from typing import Any, Iterator, Optional, Tuple, List, Iterable
from dataclasses import dataclass
from asciimatics import constants

# Diagnostic logging
logger = getLogger(__name__)


@dataclass
class _State:
    """
    Internal state class for all parsers.
    """

    text = ""
    attributes: Optional[list[Optional[int]]] = None
    init_colours = False
    offset = 0
    last_offset = 0
    cursor = 0


class Parser(metaclass=ABCMeta):
    """
    Abstract class to represent text parsers that extract colour control codes from raw text and
    convert them to displayable text and associated colour maps.
    """

    #: Command to display some text.  Parameter is the text to display
    DISPLAY_TEXT = 0
    #: Command to change active colour tuple.  Parameters are the 3-tuple of (fg, attr, bg)
    CHANGE_COLOURS = 1
    #: Command to move cursor to abs position.  Parameters are (x, y) where each are absolute positions.
    MOVE_ABSOLUTE = 2
    #: Command to move cursor to relative position.  Parameters are (x, y) where each are relative positions.
    MOVE_RELATIVE = 3
    #: Command to delete part of the current line. Params are 0, 1 and 2 for end, start, all.
    DELETE_LINE = 4
    #: Command to delete next N characters from this line.
    DELETE_CHARS = 5
    #: Next tab stop
    NEXT_TAB = 6
    #: Set cursor visibility.  Param is boolean setting True=visible
    SHOW_CURSOR = 7
    #: Clear the screen.  No parameters.
    CLEAR_SCREEN = 8
    #: Save the cursor position.  No parameters.
    SAVE_CURSOR = 9
    #: Restore the cursor position.  No parameters.
    RESTORE_CURSOR = 10

    def __init__(self):
        """
        Initialize the parser.
        """
        self._state = _State()

    def reset(self, text: str, colours: Optional[Iterable[Optional[int]]]):
        """
        Reset the parser to analyze the supplied raw text.

        :param text: raw text to process.
        :param colours: colour tuple to initialise the colour map.
        """
        pass

    @abstractmethod
    def parse(self) -> Iterator[Tuple[int, int, Any]]:
        """
        Generator to return coloured text from raw text.

        Generally returns a stream of text/color tuple/offset tuples.  If there is a colour update with no
        visible text, the first element of the tuple may be None.

        :returns: a 3-tuple of (start offset in raw text, command to execute, parameters)
        """

    def append(self, text: str):
        """
        Append more text to the current text being processed.

        :param text: raw text to process.
        """
        self._state.text += text


class ControlCodeParser(Parser):
    """
    Parser to replace all control codes with a readable version - e.g. "^M" for carriage return.
    """

    def parse(self) -> Iterator[Tuple[int, int, Any]]:
        """
        Generator to return coloured text from raw text.

        :returns: a 3-tuple of (start offset in raw text, command to execute, parameters)
        """
        pass


class AsciimaticsParser(Parser):
    """
    Parser to handle Asciimatics rendering escape strings.
    """

    # Regular expression for use to find colour sequences in multi-colour text.
    # It should match ${n}, ${m,n} or ${m,n,o}
    _colour_sequence = re.compile(constants.COLOUR_REGEX)

    def parse(self) -> Iterator[Tuple[int, int, Any]]:
        """
        Generator to return coloured text from raw text.

        :returns: a 3-tuple of (start offset in raw text, command to execute, parameters)
        """
        pass


class AnsiTerminalParser(Parser):
    """
    Parser to handle ANSI terminal escape codes.
    """

    # Regular expression for use to find colour sequences in multi-colour text.
    _colour_sequence = re.compile(r"^(\x1B\[([^@-~]*)([@-~]))(.*)")
    _os_cmd = re.compile(r"^(\x1B].*\x07)(.*)")

    def reset(self, text: str, colours: Optional[Iterable[Optional[int]]]):
        """
        Reset the parser to analyze the supplied raw text.

        :param text: raw text to process.
        :param colours: colour tuple to initialise the colour map.
        """
        pass

