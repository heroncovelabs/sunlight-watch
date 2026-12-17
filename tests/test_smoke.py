from sunlight_watch import __version__
from sunlight_watch.cli import main


def test_version_and_cli_smoke():
    assert __version__ == "0.1.0"
    assert main([]) == 0
