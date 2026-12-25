
import pytest
from modules.internal_marks import validate_marks


def test_valid_marks():
    assert validate_marks(18, 20) is True


def test_full_marks():
    assert validate_marks(20, 20) is True


def test_marks_above_maximum():
    assert validate_marks(25, 20) is False


def test_negative_marks():
    assert validate_marks(-5, 20) is False


def test_zero_maximum():
    with pytest.raises(ValueError):
        validate_marks(10, 0)
def test_zero_obtained_marks():
    assert validate_marks(0, 20) is True