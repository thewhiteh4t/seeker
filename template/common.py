#!/usr/bin/env python3
"""Shared helpers for the template `mod_*.py` scripts.

Every template module follows the same pattern: read some parameters
(from env vars or interactive input), substitute them into an
`index_temp.html` file, and write the result to `index.html`. This
module factors that pattern out so individual `mod_*.py` files stay
short and declarative.

This only touches how templates are *generated*; it does not change
any template's HTML/CSS/JS content.
"""
import os
import shutil
from pathlib import Path
from typing import Optional

import utils

R = '\033[31m'  # red
G = '\033[32m'  # green
C = '\033[36m'  # cyan
W = '\033[0m'   # white

DEBUG_HTTPS_SNIPPET = 'window.location = "https:" + restOfUrl;'


def get_param(env_name: str, prompt: str) -> str:
    """Read a parameter from an env var, falling back to interactive input."""
    value = os.getenv(env_name)
    if value is None:
        return input(f'{G}[+] {C}{prompt}:{W} ')
    utils.print(f'{G}[+] {C}{prompt} :{W} {value}')
    return value


def strip_https_redirect_if_debug(html: str) -> str:
    """Disable the forced HTTP->HTTPS redirect when DEBUG_HTTP is set."""
    if os.getenv('DEBUG_HTTP'):
        return html.replace(DEBUG_HTTPS_SNIPPET, '')
    return html


def render_template(template_dir: str, replacements: dict) -> str:
    """Read `template_dir/index_temp.html`, apply replacements, return the HTML."""
    temp_path = Path('template') / template_dir / 'index_temp.html'
    html = temp_path.read_text()
    html = strip_https_redirect_if_debug(html)
    for placeholder, value in replacements.items():
        html = html.replace(placeholder, value)
    return html


def write_index(template_dir: str, html: str) -> None:
    out_path = Path('template') / template_dir / 'index.html'
    out_path.write_text(html)


def resolve_image(template_dir: str, image_source: str) -> str:
    """Fetch or copy `image_source` into `template/<template_dir>/images/` and
    return the relative path (`images/<name>`) to use inside the HTML.

    Exits the process on failure, matching the previous per-template behaviour.
    """
    images_dir = Path('template') / template_dir / 'images'
    images_dir.mkdir(parents=True, exist_ok=True)

    downloaded = utils.downloadImageFromUrl(image_source, str(images_dir))
    if downloaded:
        img_name = Path(downloaded).name
    else:
        img_name = Path(image_source).name
        try:
            shutil.copyfile(image_source, images_dir / img_name)
        except OSError as exc:
            utils.print(f'\n{R}[-] {C}Exception : {W}{exc}')
            raise SystemExit(1) from exc

    return f'images/{img_name}'
