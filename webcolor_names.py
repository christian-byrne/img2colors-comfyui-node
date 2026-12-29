"""Hex -> color name lookup across the CSS2, CSS2.1, CSS3 and HTML4 naming systems."""

from typing import Dict

import webcolors

_SPECS = ("CSS2", "CSS21", "CSS3", "HTML4")


def webcolor_hex_to_names() -> Dict[str, str]:
    """Merged {"#rrggbb": name} for every naming system; later systems win, as before.

    webcolors 24.6 removed the *_HEX_TO_NAMES dicts and 24.8 added names(spec)
    (24.6-24.7 have neither and are excluded in requirements), so
    build the same mapping from whichever API the installed version has.
    """
    merged: Dict[str, str] = {}
    for spec in _SPECS:
        legacy = getattr(webcolors, f"{spec}_HEX_TO_NAMES", None)
        if legacy is not None:
            merged.update(legacy)
            continue
        spec_name = getattr(webcolors, spec)
        hex_to_name: Dict[str, str] = {}
        for name in webcolors.names(spec_name):
            # Several names can share a hex (gray/grey); keep the first, like the old dicts.
            hex_to_name.setdefault(webcolors.name_to_hex(name, spec_name), name)
        merged.update(hex_to_name)
    return merged
