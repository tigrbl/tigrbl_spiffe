from importlib.metadata import version

import tigrbl_spiffe


def test_module_version():
    assert tigrbl_spiffe.__version__ == version("tigrbl_spiffe")
