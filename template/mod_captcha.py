#!/usr/bin/env python3
from pathlib import Path

from template import common

real_forward = common.get_param('REDIRECT', 'Enter Real Forward URL')
fake_forward = common.get_param('DISPLAY_URL', 'Enter Fake Forward URL')

js_temp_path = Path('template/captcha/js/main_temp.js')
js_out_path = Path('template/captcha/js/main.js')
js_out_path.write_text(js_temp_path.read_text().replace('REDIRECT_URL', real_forward))

html = common.render_template('captcha', {'FAKE_REDIRECT_URL': fake_forward})
common.write_index('captcha', html)
