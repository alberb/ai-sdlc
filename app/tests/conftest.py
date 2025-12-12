import sys
import pathlib
import importlib
import pytest

# Ensure the app folder is on sys.path for imports within tests
ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import datastore


@pytest.fixture(autouse=True)
def reset_store():
    # Reload app module and set a fresh DataStore
    app_module = importlib.reload(importlib.import_module('app'))
    app_module.store = datastore.DataStore()
    yield


@pytest.fixture()
def client():
    app_module = importlib.reload(importlib.import_module('app'))
    return app_module.app.test_client()
