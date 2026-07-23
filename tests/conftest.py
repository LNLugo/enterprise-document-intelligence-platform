from pathlib import Path

import pytest


@pytest.fixture
def sample_pdf():
    return Path("data/raw/employee_handbook.pdf")