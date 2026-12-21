#!/usr/bin/env python3
from template import common

title = common.get_param('TITLE', 'Group Title')
image = common.get_param('IMAGE', 'Path to Group Img (Best Size : 300x300)')
redirect = common.get_param('REDIRECT', 'Enter WhatsApp Group URL')
image_rel_path = common.resolve_image('whatsapp_redirect', image)

html = common.render_template('whatsapp_redirect', {
    '$TITLE$': title,
    'REDIRECT_URL': redirect,
    '$IMAGE$': image_rel_path,
})
common.write_index('whatsapp_redirect', html)
