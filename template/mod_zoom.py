#!/usr/bin/env python3
from template import common

html = common.render_template('zoom', {})
common.write_index('zoom', html)
