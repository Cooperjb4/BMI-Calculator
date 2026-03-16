import pytest
from BMI_calc import *


def test_height_conversion():
    assert height_conversion(5,3) == pytest.approx(1.575)
    assert height_conversion(6,10) == pytest.approx(2.05)
    assert height_conversion(4,7) == pytest.approx(1.375)


def test_weight_conversion():
    assert weight_conversion(125) == pytest.approx(56.25)
    assert weight_conversion(235) == pytest.approx(105.75)
    assert weight_conversion(95) == pytest.approx(42.75)

def test_bmi_calculation():
    height = height_conversion(5,3) 
    weight = weight_conversion(125)
    assert bmi_calculation(height, weight) == pytest.approx(22.7)

    height = height_conversion(6,10)
    weight = weight_conversion(235)
    assert bmi_calculation(height, weight) == pytest.approx(25.2)

    height = height_conversion(4,7)
    weight = weight_conversion(95)
    assert bmi_calculation(height, weight) == pytest.approx(22.6)

def test_underweight():
    assert categorize_bmi(7) == "Underweight"
    assert categorize_bmi(18.4) == "Underweight"

def test_normal_weight_lower_bound():
    assert categorize_bmi(18.5) == "Normal Weight"

def test_normal_weight():
    assert categorize_bmi(22) == "Normal Weight"

def test_normal_weight_upper_bound():
    assert categorize_bmi(24.9) == "Normal Weight"

def test_overweight_lower_bound():
    assert categorize_bmi(25) == "Overweight"

def test_overweight():
    assert categorize_bmi(27) == "Overweight"

def test_overweight_upper_bound():
    assert categorize_bmi(29.9) == "Overweight"

def test_obese():
    assert categorize_bmi(30) == "Obese"
    assert categorize_bmi(75) == "Obese"
