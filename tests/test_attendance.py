
import pytest
from modules.attendance import predict_attendance


def test_attendance_calculation():
    result = predict_attendance(25, 40, 10)

    assert result["current"] == 62.5
    assert result["projected"] == 70.0
    assert result["eligible"] is False


def test_eligible_attendance():
    result = predict_attendance(35, 40, 0)

    assert result["eligible"] is True


def test_invalid_attended_classes():
    with pytest.raises(ValueError):
        predict_attendance(45, 40, 0)


def test_zero_conducted_classes():
    with pytest.raises(ValueError):
        predict_attendance(0, 0, 0)


def test_negative_upcoming_classes():
    with pytest.raises(ValueError):
        predict_attendance(25, 40, -5)
def test_exact_75_percent_attendance():
    result = predict_attendance(30, 40, 0)

    assert result["current"] == 75.0
    assert result["eligible"] is True