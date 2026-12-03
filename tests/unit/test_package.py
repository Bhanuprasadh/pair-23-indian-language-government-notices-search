from importlib.metadata import version

import indicnotice


def test_package_version() -> None:
    assert indicnotice.__version__ == version("indicnotice")
