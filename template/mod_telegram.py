#!/usr/bin/env python3
from template import common

title = common.get_param('TITLE', 'Group Title')
image = common.get_param('IMAGE', 'Image Path (Best Size : 300x300)')
desc = common.get_param('DESC', 'Group Description')
mem_num = common.get_param('MEM_NUM', 'Number of Members')
online_num = common.get_param('ONLINE_NUM', 'Number of Members Online')
image_rel_path = common.resolve_image('telegram', image)

html = common.render_template('telegram', {
    '$TITLE$': title,
    '$DESC$': desc,
    '$MEMBERS$': mem_num,
    '$ONLINE$': online_num,
    '$IMAGE$': image_rel_path,
})
common.write_index('telegram', html)
