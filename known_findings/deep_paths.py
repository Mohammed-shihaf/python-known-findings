"""Fifteen decisions at nesting level three with one way out that no test takes."""


def deep_01(outer, middle, inner):
    """Return a value from the third level."""
    if outer:
        if middle:
            if inner:  # KF-DEP-01
                return 1
            return 101
    return 0


def deep_02(outer, middle, inner):
    """Return a value from the third level."""
    if outer:
        if middle:
            if inner:  # KF-DEP-02
                return 2
            return 102
    return 0


def deep_03(outer, middle, inner):
    """Return a value from the third level."""
    if outer:
        if middle:
            if inner:  # KF-DEP-03
                return 3
            return 103
    return 0


def deep_04(outer, middle, inner):
    """Return a value from the third level."""
    if outer:
        if middle:
            if inner:  # KF-DEP-04
                return 4
            return 104
    return 0


def deep_05(outer, middle, inner):
    """Return a value from the third level."""
    if outer:
        if middle:
            if inner:  # KF-DEP-05
                return 5
            return 105
    return 0


def deep_06(outer, middle, inner):
    """Return a value from the third level."""
    if outer:
        if middle:
            if inner:  # KF-DEP-06
                return 6
            return 106
    return 0


def deep_07(outer, middle, inner):
    """Return a value from the third level."""
    if outer:
        if middle:
            if inner:  # KF-DEP-07
                return 7
            return 107
    return 0


def deep_08(outer, middle, inner):
    """Return a value from the third level."""
    if outer:
        if middle:
            if inner:  # KF-DEP-08
                return 8
            return 108
    return 0


def deep_09(outer, middle, inner):
    """Return a value from the third level."""
    if outer:
        if middle:
            if inner:  # KF-DEP-09
                return 9
            return 109
    return 0


def deep_10(outer, middle, inner):
    """Return a value from the third level."""
    if outer:
        if middle:
            if inner:  # KF-DEP-10
                return 10
            return 110
    return 0


def deep_11(outer, middle, inner):
    """Return a value from the third level."""
    if outer:
        if middle:
            if inner:  # KF-DEP-11
                return 11
            return 111
    return 0


def deep_12(outer, middle, inner):
    """Return a value from the third level."""
    if outer:
        if middle:
            if inner:  # KF-DEP-12
                return 12
            return 112
    return 0


def deep_13(outer, middle, inner):
    """Return a value from the third level."""
    if outer:
        if middle:
            if inner:  # KF-DEP-13
                return 13
            return 113
    return 0


def deep_14(outer, middle, inner):
    """Return a value from the third level."""
    if outer:
        if middle:
            if inner:  # KF-DEP-14
                return 14
            return 114
    return 0


def deep_15(outer, middle, inner):
    """Return a value from the third level."""
    if outer:
        if middle:
            if inner:  # KF-DEP-15
                return 15
            return 115
    return 0
