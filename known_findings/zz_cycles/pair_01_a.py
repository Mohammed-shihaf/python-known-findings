"""Module a of pair 01."""

import known_findings.zz_cycles.pair_01_b as other  # KF-CYC-01

NAME_A = "01a"


def partner_a():
    """Return the name of the other module."""
    return other.NAME_B
