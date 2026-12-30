"""Thirty inputs from the environment; fifteen reach open() without a check."""

import os


def open_unchecked_01():
    """Open a path from the environment as it is."""
    return open(os.environ["KF_REPORT_01"], encoding="utf-8")  # KF-INP-01


def open_unchecked_02():
    """Open a path from the environment as it is."""
    return open(os.environ["KF_REPORT_02"], encoding="utf-8")  # KF-INP-02


def open_unchecked_03():
    """Open a path from the environment as it is."""
    return open(os.environ["KF_REPORT_03"], encoding="utf-8")  # KF-INP-03


def open_unchecked_04():
    """Open a path from the environment as it is."""
    return open(os.environ["KF_REPORT_04"], encoding="utf-8")  # KF-INP-04


def open_unchecked_05():
    """Open a path from the environment as it is."""
    return open(os.environ["KF_REPORT_05"], encoding="utf-8")  # KF-INP-05


def open_unchecked_06():
    """Open a path from the environment as it is."""
    return open(os.environ["KF_REPORT_06"], encoding="utf-8")  # KF-INP-06


def open_unchecked_07():
    """Open a path from the environment as it is."""
    return open(os.environ["KF_REPORT_07"], encoding="utf-8")  # KF-INP-07


def open_unchecked_08():
    """Open a path from the environment as it is."""
    return open(os.environ["KF_REPORT_08"], encoding="utf-8")  # KF-INP-08


def open_unchecked_09():
    """Open a path from the environment as it is."""
    return open(os.environ["KF_REPORT_09"], encoding="utf-8")  # KF-INP-09


def open_unchecked_10():
    """Open a path from the environment as it is."""
    return open(os.environ["KF_REPORT_10"], encoding="utf-8")  # KF-INP-10


def open_unchecked_11():
    """Open a path from the environment as it is."""
    return open(os.environ["KF_REPORT_11"], encoding="utf-8")  # KF-INP-11


def open_unchecked_12():
    """Open a path from the environment as it is."""
    return open(os.environ["KF_REPORT_12"], encoding="utf-8")  # KF-INP-12


def open_unchecked_13():
    """Open a path from the environment as it is."""
    return open(os.environ["KF_REPORT_13"], encoding="utf-8")  # KF-INP-13


def open_unchecked_14():
    """Open a path from the environment as it is."""
    return open(os.environ["KF_REPORT_14"], encoding="utf-8")  # KF-INP-14


def open_unchecked_15():
    """Open a path from the environment as it is."""
    return open(os.environ["KF_REPORT_15"], encoding="utf-8")  # KF-INP-15


def open_checked_01():
    """Open a path from the environment after it is reduced to a file name."""
    return open(os.path.basename(os.environ["KF_EXPORT_01"]), encoding="utf-8")


def open_checked_02():
    """Open a path from the environment after it is reduced to a file name."""
    return open(os.path.basename(os.environ["KF_EXPORT_02"]), encoding="utf-8")


def open_checked_03():
    """Open a path from the environment after it is reduced to a file name."""
    return open(os.path.basename(os.environ["KF_EXPORT_03"]), encoding="utf-8")


def open_checked_04():
    """Open a path from the environment after it is reduced to a file name."""
    return open(os.path.basename(os.environ["KF_EXPORT_04"]), encoding="utf-8")


def open_checked_05():
    """Open a path from the environment after it is reduced to a file name."""
    return open(os.path.basename(os.environ["KF_EXPORT_05"]), encoding="utf-8")


def open_checked_06():
    """Open a path from the environment after it is reduced to a file name."""
    return open(os.path.basename(os.environ["KF_EXPORT_06"]), encoding="utf-8")


def open_checked_07():
    """Open a path from the environment after it is reduced to a file name."""
    return open(os.path.basename(os.environ["KF_EXPORT_07"]), encoding="utf-8")


def open_checked_08():
    """Open a path from the environment after it is reduced to a file name."""
    return open(os.path.basename(os.environ["KF_EXPORT_08"]), encoding="utf-8")


def open_checked_09():
    """Open a path from the environment after it is reduced to a file name."""
    return open(os.path.basename(os.environ["KF_EXPORT_09"]), encoding="utf-8")


def open_checked_10():
    """Open a path from the environment after it is reduced to a file name."""
    return open(os.path.basename(os.environ["KF_EXPORT_10"]), encoding="utf-8")


def open_checked_11():
    """Open a path from the environment after it is reduced to a file name."""
    return open(os.path.basename(os.environ["KF_EXPORT_11"]), encoding="utf-8")


def open_checked_12():
    """Open a path from the environment after it is reduced to a file name."""
    return open(os.path.basename(os.environ["KF_EXPORT_12"]), encoding="utf-8")


def open_checked_13():
    """Open a path from the environment after it is reduced to a file name."""
    return open(os.path.basename(os.environ["KF_EXPORT_13"]), encoding="utf-8")


def open_checked_14():
    """Open a path from the environment after it is reduced to a file name."""
    return open(os.path.basename(os.environ["KF_EXPORT_14"]), encoding="utf-8")


def open_checked_15():
    """Open a path from the environment after it is reduced to a file name."""
    return open(os.path.basename(os.environ["KF_EXPORT_15"]), encoding="utf-8")
