import copy

import pytest

import app as app_module


@pytest.fixture
def client():
    original = copy.deepcopy(app_module.POKEMON)
    with app_module.app.test_client() as client:
        yield client
    app_module.POKEMON[:] = original
