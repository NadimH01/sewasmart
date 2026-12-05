import pytest

from sewasmart.data.parse import parse_rent, parse_size


@pytest.mark.parametrize(
    ("raw", "expected"),
    [
        ("RM 4 200 per month", 4200.0),  # thousands written with a space
        ("RM 950 per month", 950.0),  # no thousands separator
        ("RM 1 299 per month", 1299.0),  # thousands written with a space
        (None, None),  # missing value
        ("", None),  # empty string
    ],
)
def test_parse_rent(raw, expected):
    assert parse_rent(raw) == expected


@pytest.mark.parametrize(
    ("raw", "expected"),
    [
        ("1842 sq.ft.", 1842.0),
        ("1,200 sq.ft.", 1200.0),  # comma as thousands separator
        (None, None),
        ("no size given", None),  # text with no digits
    ],
)
def test_parse_size(raw, expected):
    assert parse_size(raw) == expected
