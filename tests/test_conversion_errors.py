import pytest

from stringtopy import str_to_float_converter, str_to_int_converter


@pytest.mark.parametrize("factory, text, error", [
    (str_to_float_converter, "1/0", ZeroDivisionError),
    (str_to_int_converter, "1/0", ZeroDivisionError),
    (str_to_float_converter, "1e400", OverflowError),
])
def test_numeric_conversion_errors(factory, text, error):
    with pytest.raises(error):
        factory()(text)
    assert factory(use_none_on_fail=True)(text) is None
