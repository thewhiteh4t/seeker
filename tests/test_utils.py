import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import utils


def test_print_passes_through_on_tty(monkeypatch, capsys):
    monkeypatch.setattr(sys.stdout, 'isatty', lambda: True)
    utils.print('\x1b[31mred text\x1b[0m')
    assert capsys.readouterr().out == '\x1b[31mred text\x1b[0m\n'


def test_print_strips_ansi_when_not_a_tty(monkeypatch, capsys):
    monkeypatch.setattr(sys.stdout, 'isatty', lambda: False)
    utils.print('\x1b[31mred text\x1b[0m')
    assert capsys.readouterr().out == ' red text \n'


def test_download_image_rejects_non_http_url(tmp_path):
    assert utils.downloadImageFromUrl('/local/path.jpg', str(tmp_path)) is None


def test_download_image_saves_file(tmp_path, monkeypatch):
    class FakeResponse:
        content = b'fake-image-bytes'

        def raise_for_status(self):
            pass

    monkeypatch.setattr(utils.requests, 'get', lambda url, timeout=10: FakeResponse())

    saved_path = utils.downloadImageFromUrl('https://example.com/img.jpg', str(tmp_path))

    assert saved_path is not None
    assert Path(saved_path).read_bytes() == b'fake-image-bytes'
    assert Path(saved_path).parent == tmp_path


def test_download_image_handles_request_error(tmp_path, monkeypatch):
    def raise_error(url, timeout=10):
        raise utils.requests.RequestException('boom')

    monkeypatch.setattr(utils.requests, 'get', raise_error)

    assert utils.downloadImageFromUrl('https://example.com/img.jpg', str(tmp_path)) is None
