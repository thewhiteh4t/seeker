#!/usr/bin/env python3
import os

from template import common

G, C, W = common.G, common.C, common.W

redirect = os.getenv('REDIRECT')
sitename = os.getenv('SITENAME')
title = os.getenv('TITLE')
imageUrl = os.getenv('IMAGE')
desc = os.getenv('DESC')

reuse_previous = 'n'
if not any([redirect, sitename, title, imageUrl, desc]):
    reuse_previous = input(f'{G}[+] {C}Do you want to reuse previous configs? (Y/N) : {W}')

if reuse_previous.lower() != 'y':
    redirect = common.get_param('REDIRECT', 'Enter Target URL (YouTube,Blog etc)')
    sitename = common.get_param('SITENAME', 'Site Name')
    title = common.get_param('TITLE', 'Title')
    imageUrl = common.get_param('IMAGE', 'Image URL')
    desc = common.get_param('DESC', 'Description')

    html = common.render_template('custom_og_tags', {
        '$SITE_NAME$': sitename,
        'REDIRECT_URL': redirect,
        '$TITLE$': title,
        '$IMG_URL$': imageUrl,
        '$DESCRIPTION$': desc,
    })
    common.write_index('custom_og_tags', html)
