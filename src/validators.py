


def is_string(value):
    return isinstance(value, str)

def non_empty(value):
    return isinstance(value, str) and value.strip != 0

def is_integer(value):
    return isinstance(value, int)

def min_0(value):
    return isinstance(value, int) and value >= 0

def max_100(value):
    return isinstance(value, int) and value <= 100

def contains_at(value):
    return isinstance(value, str) and "@" in value

def is_boolean(value):
    return isinstance(value, bool)
