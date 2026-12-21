from importlib.metadata import version

import archviewer


def test_package_reports_the_installed_version():
    assert archviewer.__version__ == version("archviewer")
