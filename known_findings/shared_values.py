"""Fifteen module values whose use inside a function no test reaches."""

VALUE_01 = 1
VALUE_02 = 2
VALUE_03 = 3
VALUE_04 = 4
VALUE_05 = 5
VALUE_06 = 6
VALUE_07 = 7
VALUE_08 = 8
VALUE_09 = 9
VALUE_10 = 10
VALUE_11 = 11
VALUE_12 = 12
VALUE_13 = 13
VALUE_14 = 14
VALUE_15 = 15


def shared_01(use_it):
    """Return the shared value when it is wanted."""
    if use_it:
        return VALUE_01  # KF-SHR-01
    return 0


def shared_02(use_it):
    """Return the shared value when it is wanted."""
    if use_it:
        return VALUE_02  # KF-SHR-02
    return 0


def shared_03(use_it):
    """Return the shared value when it is wanted."""
    if use_it:
        return VALUE_03  # KF-SHR-03
    return 0


def shared_04(use_it):
    """Return the shared value when it is wanted."""
    if use_it:
        return VALUE_04  # KF-SHR-04
    return 0


def shared_05(use_it):
    """Return the shared value when it is wanted."""
    if use_it:
        return VALUE_05  # KF-SHR-05
    return 0


def shared_06(use_it):
    """Return the shared value when it is wanted."""
    if use_it:
        return VALUE_06  # KF-SHR-06
    return 0


def shared_07(use_it):
    """Return the shared value when it is wanted."""
    if use_it:
        return VALUE_07  # KF-SHR-07
    return 0


def shared_08(use_it):
    """Return the shared value when it is wanted."""
    if use_it:
        return VALUE_08  # KF-SHR-08
    return 0


def shared_09(use_it):
    """Return the shared value when it is wanted."""
    if use_it:
        return VALUE_09  # KF-SHR-09
    return 0


def shared_10(use_it):
    """Return the shared value when it is wanted."""
    if use_it:
        return VALUE_10  # KF-SHR-10
    return 0


def shared_11(use_it):
    """Return the shared value when it is wanted."""
    if use_it:
        return VALUE_11  # KF-SHR-11
    return 0


def shared_12(use_it):
    """Return the shared value when it is wanted."""
    if use_it:
        return VALUE_12  # KF-SHR-12
    return 0


def shared_13(use_it):
    """Return the shared value when it is wanted."""
    if use_it:
        return VALUE_13  # KF-SHR-13
    return 0


def shared_14(use_it):
    """Return the shared value when it is wanted."""
    if use_it:
        return VALUE_14  # KF-SHR-14
    return 0


def shared_15(use_it):
    """Return the shared value when it is wanted."""
    if use_it:
        return VALUE_15  # KF-SHR-15
    return 0
