
import pytest
from modules.cgpa import calculate_cgpa


def test_cgpa_calculation():
    semesters = [(20, 8.5), (22, 9.0), (18, 8.0)]

    assert calculate_cgpa(semesters) == 8.53


def test_invalid_sgpa():
    with pytest.raises(ValueError):
        calculate_cgpa([(20, 11)])


def test_invalid_credits():
    with pytest.raises(ValueError):
        calculate_cgpa([(0, 9)])


def test_empty_semesters():
    with pytest.raises(ValueError):
        calculate_cgpa([])
def test_cgpa_boundary_values():
    semesters = [(20, 0), (20, 10)]

    assert calculate_cgpa(semesters) == 5.0