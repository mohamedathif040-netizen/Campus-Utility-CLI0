
import pytest
from modules.sgpa import calculate_sgpa


def test_sgpa_calculation():
    subjects = [(4, 9), (3, 8), (3, 10)]

    assert calculate_sgpa(subjects) == 9.0


def test_invalid_grade():
    with pytest.raises(ValueError):
        calculate_sgpa([(4, 11)])


def test_invalid_credits():
    with pytest.raises(ValueError):
        calculate_sgpa([(0, 9)])


def test_empty_subjects():
    with pytest.raises(ValueError):
        calculate_sgpa([])
def test_sgpa_boundary_values():
    subjects = [(2, 0), (2, 10)]

    assert calculate_sgpa(subjects) == 5.0