import pytest

from checker import Checker

@pytest.mark.parametrize("testcase", [["ABC", "ABC", 60], ["ABCD", "ab", 0]])
def test_length_checker(testcase):
    assert Checker().length_check(testcase[0], testcase[1]) == testcase[2]