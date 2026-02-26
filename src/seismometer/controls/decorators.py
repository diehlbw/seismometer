# -*- coding: utf-8 -*-
"""
As for all of the utils subpackage, no other custom sub-packages should be referenced.
"""
import logging

from IPython.display import HTML

from seismometer.core.decorators import DiskCachedFunction

logger = logging.getLogger("seismometer")


def html_load(filepath) -> HTML:
    return HTML(filepath.read_text())


def html_save(html, filepath) -> None:
    filepath.write_text(html.data)


disk_cached_html_segment = DiskCachedFunction("html", save_fn=html_save, load_fn=html_load, return_type=HTML)
