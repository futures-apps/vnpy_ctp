import os
import sys


if sys.platform == "win32":
	_dll_directory = os.add_dll_directory(os.path.dirname(__file__))

from .vnctpmd import MdApi      # noqa
from .vnctptd import TdApi      # noqa
from .ctp_constant import *     # noqa
