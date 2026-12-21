#!/usr/bin/env python3
from template import common

redirect = common.get_param('REDIRECT', 'Enter GDrive File URL')

html = common.render_template('gdrive', {'REDIRECT_URL': redirect})
common.write_index('gdrive', html)
