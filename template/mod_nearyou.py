#!/usr/bin/env python3
from template import common

html = common.render_template('nearyou', {})
common.write_index('nearyou', html)
