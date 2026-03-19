```python
import pytest
from unittest.mock import patch
from your_module import greet, calculate_sum  # Adjust the import according to your module name

def test_greet_happy_path():
    assert greet("Alice") == "Hello, Alice! Welcome to Python."

def test_greet_empty_name():
    assert greet("") == "Hello, ! Welcome to Python."

def test_calculate_sum_happy_path():
    assert calculate_sum(5) == 15  # 1 + 2 + 3 + 4 + 5 = 15

def test_calculate_sum_edge_case_zero():
    assert calculate_sum(0) == 0  # No numbers to sum.

def test_calculate_sum_edge_case_negative():
    assert calculate_sum(-5) == 0  # Treating negative input as zero.

def test_calculate_sum_large_number():
    assert calculate_sum(1000) == 500500  # Test sum for a larger number.

def test_greet_invalid_input():
    with pytest.raises(TypeError):
        greet(123)  # Passing an integer instead of a string.

def test_calculate_sum_non_integer():
    with pytest.raises(TypeError):
        calculate_sum("10")  # Passing a string instead of an integer.

@patch('builtins.input', side_effect=["Alice", "5"])
def test_main_happy_path(mock_input):
    with patch('builtins.print') as mock_print:
        from your_module import main  # Adjust according to your module
        main()
        mock_print.assert_any_call("Hello, Alice! Welcome to Python.")
        mock_print.assert_any_call("The sum of numbers from 1 to 5 is 15.")

@patch('builtins.input', side_effect=["", "0"])
def test_main_edge_case_empty_name_and_zero(mock_input):
    with patch('builtins.print') as mock_print:
        from your_module import main  # Adjust according to your module
        main()
        mock_print.assert_any_call("Hello, ! Welcome to Python.")
        mock_print.assert_any_call("The sum of numbers from 1 to 0 is 0.")
```