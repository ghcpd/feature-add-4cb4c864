"""Synthetic tests for regression: custom integer-like indent values
must continue to work with simplejson.dumps().
"""
import simplejson as json


class CustomIndent(object):
    """A custom integer-like type that only implements __mul__."""

    def __init__(self, n):
        self._n = n

    def __mul__(self, other):
        return self._n * other


class CustomIndentWithRmul(object):
    """A custom integer-like type that implements both __mul__ and __rmul__."""

    def __init__(self, n):
        self._n = n

    def __mul__(self, other):
        return self._n * other

    def __rmul__(self, other):
        return other * self._n


def test_custom_indent_type_produces_correct_output():
    """Passing a custom integer-like object as indent should produce
    correctly indented JSON, matching what the equivalent int would give."""
    data = [0, 1, 2]
    result = json.dumps(data, indent=CustomIndent(3))
    expected = '[\n   0,\n   1,\n   2\n]'
    assert result == expected, "got: %r" % result


def test_custom_indent_type_dict():
    """Custom integer-like indent should work for dict encoding too."""
    data = {"a": 1, "b": 2}
    result = json.dumps(data, indent=CustomIndent(2), sort_keys=True)
    expected = '{\n  "a": 1,\n  "b": 2\n}'
    assert result == expected, "got: %r" % result


def test_custom_indent_type_nested():
    """Custom indent type should work with nested structures."""
    data = {"x": [1, 2]}
    result = json.dumps(data, indent=CustomIndent(4), sort_keys=True)
    expected = json.dumps(data, indent=4, sort_keys=True)
    assert result == expected, "got: %r, expected: %r" % (result, expected)


def test_custom_indent_type_encoder_class():
    """Custom indent type should work when using JSONEncoder directly."""
    encoder = json.JSONEncoder(indent=CustomIndent(2), sort_keys=True)
    data = {"key": "value"}
    result = encoder.encode(data)
    expected = '{\n  "key": "value"\n}'
    assert result == expected, "got: %r" % result


def test_custom_indent_with_rmul():
    """Custom type with __rmul__ should also work (sanity check)."""
    data = [10, 20]
    result = json.dumps(data, indent=CustomIndentWithRmul(2))
    expected = '[\n  10,\n  20\n]'
    assert result == expected, "got: %r" % result


def test_regular_int_indent_still_works():
    """Standard integer indent values must continue to work."""
    data = [1, 2, 3]
    assert json.dumps(data, indent=2) == '[\n  1,\n  2,\n  3\n]'
    assert json.dumps(data, indent=0) == '[\n1,\n2,\n3\n]'
    assert json.dumps(data, indent=4) == '[\n    1,\n    2,\n    3\n]'


def test_string_indent_unaffected():
    """String indent values should remain unaffected."""
    data = [1, 2]
    assert json.dumps(data, indent='\t') == '[\n\t1,\n\t2\n]'
    assert json.dumps(data, indent='  ') == '[\n  1,\n  2\n]'
