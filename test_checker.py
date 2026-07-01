import pytest

from checker import Checker

@pytest.mark.parametrize("testcase", [["ABC", "ABC", 60], ["ABCD", "EF", 0]])
def test_length_checker(testcase):
    assert Checker().length_check(testcase[0], testcase[1]) == testcase[2]

@pytest.mark.parametrize("testcase", [["ASD", "DSA", 40], ["ABCD", "EF", 0]])
def test_alphabet_checker(testcase):
    assert Checker().alphabet_check(testcase[0], testcase[1]) == testcase[2]
