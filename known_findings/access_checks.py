"""Thirty file deletions; fifteen have no permission check."""

import os


def authorize(user):
    """Stop anyone who is not an administrator."""
    if user != "admin":
        raise PermissionError(user)


def delete_unchecked_01(path):
    """Delete a file without a permission check."""
    os.remove(path)  # KF-ACC-01


def delete_unchecked_02(path):
    """Delete a file without a permission check."""
    os.remove(path)  # KF-ACC-02


def delete_unchecked_03(path):
    """Delete a file without a permission check."""
    os.remove(path)  # KF-ACC-03


def delete_unchecked_04(path):
    """Delete a file without a permission check."""
    os.remove(path)  # KF-ACC-04


def delete_unchecked_05(path):
    """Delete a file without a permission check."""
    os.remove(path)  # KF-ACC-05


def delete_unchecked_06(path):
    """Delete a file without a permission check."""
    os.remove(path)  # KF-ACC-06


def delete_unchecked_07(path):
    """Delete a file without a permission check."""
    os.remove(path)  # KF-ACC-07


def delete_unchecked_08(path):
    """Delete a file without a permission check."""
    os.remove(path)  # KF-ACC-08


def delete_unchecked_09(path):
    """Delete a file without a permission check."""
    os.remove(path)  # KF-ACC-09


def delete_unchecked_10(path):
    """Delete a file without a permission check."""
    os.remove(path)  # KF-ACC-10


def delete_unchecked_11(path):
    """Delete a file without a permission check."""
    os.remove(path)  # KF-ACC-11


def delete_unchecked_12(path):
    """Delete a file without a permission check."""
    os.remove(path)  # KF-ACC-12


def delete_unchecked_13(path):
    """Delete a file without a permission check."""
    os.remove(path)  # KF-ACC-13


def delete_unchecked_14(path):
    """Delete a file without a permission check."""
    os.remove(path)  # KF-ACC-14


def delete_unchecked_15(path):
    """Delete a file without a permission check."""
    os.remove(path)  # KF-ACC-15


def delete_checked_01(user, path):
    """Delete a file after a permission check."""
    authorize(user)
    os.remove(path)


def delete_checked_02(user, path):
    """Delete a file after a permission check."""
    authorize(user)
    os.remove(path)


def delete_checked_03(user, path):
    """Delete a file after a permission check."""
    authorize(user)
    os.remove(path)


def delete_checked_04(user, path):
    """Delete a file after a permission check."""
    authorize(user)
    os.remove(path)


def delete_checked_05(user, path):
    """Delete a file after a permission check."""
    authorize(user)
    os.remove(path)


def delete_checked_06(user, path):
    """Delete a file after a permission check."""
    authorize(user)
    os.remove(path)


def delete_checked_07(user, path):
    """Delete a file after a permission check."""
    authorize(user)
    os.remove(path)


def delete_checked_08(user, path):
    """Delete a file after a permission check."""
    authorize(user)
    os.remove(path)


def delete_checked_09(user, path):
    """Delete a file after a permission check."""
    authorize(user)
    os.remove(path)


def delete_checked_10(user, path):
    """Delete a file after a permission check."""
    authorize(user)
    os.remove(path)


def delete_checked_11(user, path):
    """Delete a file after a permission check."""
    authorize(user)
    os.remove(path)


def delete_checked_12(user, path):
    """Delete a file after a permission check."""
    authorize(user)
    os.remove(path)


def delete_checked_13(user, path):
    """Delete a file after a permission check."""
    authorize(user)
    os.remove(path)


def delete_checked_14(user, path):
    """Delete a file after a permission check."""
    authorize(user)
    os.remove(path)


def delete_checked_15(user, path):
    """Delete a file after a permission check."""
    authorize(user)
    os.remove(path)
