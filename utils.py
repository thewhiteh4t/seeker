#!/usr/bin/env python3
"""Small shared helpers used across seeker.py and the template modules."""
import builtins
import re
import sys
import uuid
from pathlib import Path
from typing import Optional

import requests

_ANSI_RE = re.compile(r'\x1b\[\d+m')


def downloadImageFromUrl(url: str, dest_dir: str, timeout: int = 10) -> Optional[str]:
    """Download an image to dest_dir and return the saved path, or None on failure."""
    if not url.startswith('http'):
        return None

    try:
        response = requests.get(url, timeout=timeout)
        response.raise_for_status()
    except requests.RequestException as exc:
        print(f'[-] Failed to download image from {url}: {exc}')
        return None

    dest_path = Path(dest_dir) / f'{uuid.uuid1()}.jpg'
    try:
        dest_path.write_bytes(response.content)
    except OSError as exc:
        print(f'[-] Failed to save image to {dest_path}: {exc}')
        return None

    return str(dest_path)


def print(ftext, **args):
    """Like builtins.print, but strips ANSI color codes when stdout isn't a tty."""
    if sys.stdout.isatty():
        builtins.print(ftext, flush=True, **args)
    else:
        builtins.print(_ANSI_RE.sub(' ', ftext), flush=True, **args)
