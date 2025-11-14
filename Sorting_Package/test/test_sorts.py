"""Unit tests for the SortFactory and its sorting algorithms.

These tests exercise the public `SortFactory.sort_data` method across the
implemented algorithms and validate input handling behavior.
"""

import pytest

# Use a relative import so the test module remains package-aware and pylint
# can resolve the import without manipulating sys.path.
from Sorting_Package.src.sort_caller import SortFactory


@pytest.fixture(scope="module")
def sort_factory():
    """Provide a single SortFactory instance for all tests in this module."""
    return SortFactory()


@pytest.mark.parametrize("algo", ["bubble", "selection", "quick", "merge"])
def test_sort_ascending(algo, sort_factory):
    """Verify algorithms sort in ascending order and do not mutate input."""
    data = [1,7,3,2,9,100,500,0,4]
    original = list(data)
    out = sort_factory.sort_data(
        algorithm_name=algo,
        ascending=True,
        list_size=len(data),
        input_list=data,
    )
    assert out == sorted(original)
    # original should not be mutated
    assert data == original


@pytest.mark.parametrize("algo", ["bubble", "selection", "quick", "merge"])
def test_sort_descending(algo, sort_factory):
    """Verify algorithms sort in descending order and do not mutate input."""
    data = [3, 7, 2, 9, 0]
    original = list(data)
    out = sort_factory.sort_data(
        algorithm_name=algo,
        ascending=False,
        list_size=len(data),
        input_list=data,
    )
    assert out == sorted(original, reverse=True)
    assert data == original


def test_non_int_raises_type_error(sort_factory):
    """Passing a non-integer element should raise TypeError."""
    with pytest.raises(TypeError):
        sort_factory.sort_data(
            algorithm_name="merge",
            ascending=True,
            list_size=3,
            input_list=[1, "a", 3],
        )


def test_size_mismatch_raises_value_error(sort_factory):
    """If the declared size doesn't match list length, raise ValueError."""
    with pytest.raises(ValueError):
        sort_factory.sort_data(
            algorithm_name="quick",
            ascending=True,
            list_size=2,
            input_list=[1, 2, 3],
        )
