"""
ComfyUI-srnodes
~~~~~~~~~~~~~~~
Custom nodes by SR.

Install:  drop this folder into  ComfyUI/custom_nodes/
"""

from .Load_JSON_as_string_node import NODE_CLASS_MAPPINGS, NODE_DISPLAY_NAME_MAPPINGS

WEB_DIRECTORY = "js"

__all__ = ["NODE_CLASS_MAPPINGS", "NODE_DISPLAY_NAME_MAPPINGS", "WEB_DIRECTORY"]
