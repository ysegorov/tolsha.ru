import os
import logging
import subprocess

from jinja2 import Environment
from jinja2.ext import Extension

logger = logging.getLogger("wt.templates")


def image_dimensions(*parts: str) -> tuple[int, int]:
    filename = os.path.join(*parts)
    stat, info = subprocess.getstatusoutput('identify "%s"' % filename)
    if stat == 0:
        info = info.split()
        if len(info) > 3:
            dim = info[2]
            w, h = map(int, dim.split("x", 1))
            # logger.debug("[imgdim] filepath: %s, width: %d height: %d", filename, w, h)
            return w, h
    return 0, 0


class ImageDimension(Extension):
    def __init__(self, env: Environment) -> None:
        super().__init__(env)
        env.globals["image_dimensions"] = image_dimensions


imgdim = ImageDimension
