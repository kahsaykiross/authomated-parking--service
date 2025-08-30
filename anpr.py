"""Stub ANPR module.

For a real deployment, replace `read_plate` with a proper ANPR library or API.
This stub tries to parse a plate from:
- metadata sent by the kiosk/app
- or an uploaded filename like 'plate-ABC123.jpg'
- or a manual override text field
"""
import re
from typing import Optional

PLATE_REGEX = re.compile(r"([A-Z]{1,3}[- ]?[A-Z0-9]{3,6})", re.I)

def read_plate(filename: Optional[str] = None, hint: Optional[str] = None) -> Optional[str]:
    if hint and PLATE_REGEX.search(hint):
        return PLATE_REGEX.search(hint).group(1).upper().replace(" ", "")
    if filename and PLATE_REGEX.search(filename):
        return PLATE_REGEX.search(filename).group(1).upper().replace(" ", "")
    return None
