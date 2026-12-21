import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from template import common


@pytest.fixture
def chdir_tmp(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    return tmp_path


def test_get_param_reads_env_without_prompting(monkeypatch, capsys):
    monkeypatch.setenv('REDIRECT', 'https://example.com')
    value = common.get_param('REDIRECT', 'Enter URL')
    assert value == 'https://example.com'
    assert 'Enter URL' in capsys.readouterr().out


def test_get_param_falls_back_to_input(monkeypatch):
    monkeypatch.delenv('REDIRECT', raising=False)
    monkeypatch.setattr('builtins.input', lambda prompt: 'typed-value')
    assert common.get_param('REDIRECT', 'Enter URL') == 'typed-value'


def test_strip_https_redirect_if_debug(monkeypatch):
    html = 'before window.location = "https:" + restOfUrl; after'
    monkeypatch.setenv('DEBUG_HTTP', '1')
    assert common.strip_https_redirect_if_debug(html) == 'before  after'

    monkeypatch.delenv('DEBUG_HTTP', raising=False)
    assert common.strip_https_redirect_if_debug(html) == html


def test_render_template_applies_replacements(chdir_tmp, monkeypatch):
    monkeypatch.delenv('DEBUG_HTTP', raising=False)
    template_dir = chdir_tmp / 'template' / 'demo'
    template_dir.mkdir(parents=True)
    (template_dir / 'index_temp.html').write_text('<a href="REDIRECT_URL">$TITLE$</a>')

    html = common.render_template('demo', {'REDIRECT_URL': 'https://x', '$TITLE$': 'Hi'})

    assert html == '<a href="https://x">Hi</a>'


def test_write_index_creates_file(chdir_tmp):
    template_dir = chdir_tmp / 'template' / 'demo'
    template_dir.mkdir(parents=True)

    common.write_index('demo', '<html></html>')

    assert (template_dir / 'index.html').read_text() == '<html></html>'


def test_resolve_image_downloads_when_url(chdir_tmp, monkeypatch):
    class FakeResponse:
        content = b'bytes'

        def raise_for_status(self):
            pass

    monkeypatch.setattr(common.utils.requests, 'get', lambda url, timeout=10: FakeResponse())

    rel_path = common.resolve_image('demo', 'https://example.com/pic.jpg')

    assert rel_path.startswith('images/')
    assert (chdir_tmp / 'template' / 'demo' / rel_path).exists()


def test_resolve_image_copies_local_file(chdir_tmp, monkeypatch):
    source = chdir_tmp / 'source.jpg'
    source.write_bytes(b'local-bytes')

    rel_path = common.resolve_image('demo', str(source))

    assert rel_path == 'images/source.jpg'
    copied = chdir_tmp / 'template' / 'demo' / rel_path
    assert copied.read_bytes() == b'local-bytes'


def test_resolve_image_exits_when_local_file_missing(chdir_tmp):
    with pytest.raises(SystemExit):
        common.resolve_image('demo', '/does/not/exist.jpg')
