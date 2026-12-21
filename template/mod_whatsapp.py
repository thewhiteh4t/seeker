#!/usr/bin/env python3
from template import common

title = common.get_param('TITLE', 'Group Title')
image = common.get_param('IMAGE', 'Path to Group Img (Best Size : 300x300)')
image_rel_path = common.resolve_image('whatsapp', image)

html = common.render_template('whatsapp', {
    '$TITLE$': title,
    '$IMAGE$': image_rel_path,
})
common.write_index('whatsapp', html)
