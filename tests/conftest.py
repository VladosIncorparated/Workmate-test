import pytest
import os
import tempfile

@pytest.fixture
def testDataPath():
    return "tests/data"

@pytest.fixture
def tempDir():
    dir_path = tempfile.mkdtemp(prefix="pytest_temp_")
    
    yield dir_path
    
    for root, dirs, files in os.walk(dir_path, topdown=False):
        for name in files:
            os.remove(os.path.join(root, name))
        for name in dirs:
            os.rmdir(os.path.join(root, name))
    os.rmdir(dir_path)
