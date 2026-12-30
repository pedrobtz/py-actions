import os

import iniconfig  # only with the extra, so `uv-args` arrived
import packaging

import sample


def test_the_package_and_its_dependencies_are_installed():
    assert sample.__doc__ and iniconfig and packaging


def test_pytest_got_its_arguments():
    assert "PYTEST_XDIST_WORKER" in os.environ  # from `-n auto`
