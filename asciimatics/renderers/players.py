"""
This module implements renderers that play content to the screen.
"""
from abc import abstractmethod
import json
from io import BufferedReader
from typing import List, Optional, Tuple, Iterable
from types import TracebackType
from asciimatics.renderers.base import DynamicRenderer
from asciimatics.screen import Screen
from asciimatics.parsers import AnsiTerminalParser, Parser


class AbstractScreenPlayer(DynamicRenderer):
    """
    Abstract renderer to play terminal text with support for ANSI control codes.
    """

    def __init__(self, file: BufferedReader, height: int, width: int):
        """
        :param height: required height of the renderer.
        :param width: required width of the renderer.
        """
        super().__init__(height, width, clear=False)
        self._file = file
        self._parser: Parser = AnsiTerminalParser()
        self._current_colours = [Screen.COLOUR_WHITE, Screen.A_NORMAL, Screen.COLOUR_BLACK]
        self._show_cursor = False
        self._cursor_x = 0
        self._cursor_y = 0
        self._save_cursor_x = 0
        self._save_cursor_y = 0
        self._counter = 0.0
        self._next = 0
        self._buffer: Optional[str] = None
        self.reset()


    def __enter__(self) -> "AbstractScreenPlayer":
        """
        Create context for use as a context manager.
        """
        return self

    def __exit__(self,
                 exc_type: Optional[type[BaseException]],
                 exc_value: Optional[BaseException],
                 traceback: Optional[TracebackType]):
        """
        Clear up the resources for this context.
        """
        if self._file:
            self._file.close()


    @abstractmethod
    def _render_now(self):
        """
        Render the next iteration.
        """

    def _play_content(self, text: str):
        """
        Process new raw text.

        :param text: the raw text to be processed.
        """
        pass

    def _print_at(self, text: str, x: int, y: int):
        """
        Helper function to simplify use of the renderer.
        """
        pass


class AnsiArtPlayer(AbstractScreenPlayer):
    """
    Renderer to play ANSI art text files.

    In order to tidy up files, this must be used as a context manager (i.e. using `with`).
    """

    def __init__(self,
                 filename: str,
                 height: int = 25,
                 width: int = 80,
                 encoding: str = "cp437",
                 strip: bool = False,
                 rate: int = 2):
        """
        :param filename: the file containingi the ANSI art.
        :param height: required height of the renderer.
        :param width: required width of the renderer.
        :param encoding: text encoding ofnthe file.
        :param strip: whether to strip CRLF from the file content.
        :param rate: number of lines to render on each update.
        """
        # pylint: disable-next=consider-using-with
        super().__init__(open(filename, "rb"), height, width)
        self._strip = strip
        self._rate = rate
        self._encoding = encoding



class AsciinemaPlayer(AbstractScreenPlayer):
    """
    Renderer to play terminal recordings created by asciinema.

    This only supports the version 2 file format.  Use the max_delay setting to speed up human
    interactions (i.e. to reduce delays from typing).

    In order to tidy up files, this must be used as a context manager (i.e. using `with`).
    """

    def __init__(self,
                 filename: str,
                 height: Optional[int] = None,
                 width: Optional[int] = None,
                 max_delay: Optional[float] = None):
        """
        :param filename: the file containingi the ANSI art.
        :param height: required height of the renderer.
        :param width: required width of the renderer.
        :param max_delay: maximum time interval (in secs) to wait between frame updates.
        """
        # Open the file and check it looks plausibly like a supported format.
        # pylint: disable-next=consider-using-with
        f = open(filename, "rb")
        header = json.loads(f.readline())
        if header["version"] != 2:
            f.close()
            raise RuntimeError("Unsupported file format")

        # Use file details if not overridden by constructor params.
        height = height if height else header["height"]
        width = width if width else header["width"]

        # Construct the full player now we have all the details.
        super().__init__(f, height, width)
        self._max_delay = max_delay

