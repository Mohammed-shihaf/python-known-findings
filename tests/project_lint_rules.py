"""Fifteen lint rules of this project."""

from pylint.checkers import BaseChecker


class ProjectChecker(BaseChecker):
    """Holds the messages of the project rules."""

    name = "project-rules"
    msgs = {
        "C9901": ("Project rule 01", "project-rule-01", "Rule 01 of this project."),  # KF-RUL-01
        "C9902": ("Project rule 02", "project-rule-02", "Rule 02 of this project."),  # KF-RUL-02
        "C9903": ("Project rule 03", "project-rule-03", "Rule 03 of this project."),  # KF-RUL-03
        "C9904": ("Project rule 04", "project-rule-04", "Rule 04 of this project."),  # KF-RUL-04
        "C9905": ("Project rule 05", "project-rule-05", "Rule 05 of this project."),  # KF-RUL-05
        "C9906": ("Project rule 06", "project-rule-06", "Rule 06 of this project."),  # KF-RUL-06
        "C9907": ("Project rule 07", "project-rule-07", "Rule 07 of this project."),  # KF-RUL-07
        "C9908": ("Project rule 08", "project-rule-08", "Rule 08 of this project."),  # KF-RUL-08
        "C9909": ("Project rule 09", "project-rule-09", "Rule 09 of this project."),  # KF-RUL-09
        "C9910": ("Project rule 10", "project-rule-10", "Rule 10 of this project."),  # KF-RUL-10
        "C9911": ("Project rule 11", "project-rule-11", "Rule 11 of this project."),  # KF-RUL-11
        "C9912": ("Project rule 12", "project-rule-12", "Rule 12 of this project."),  # KF-RUL-12
        "C9913": ("Project rule 13", "project-rule-13", "Rule 13 of this project."),  # KF-RUL-13
        "C9914": ("Project rule 14", "project-rule-14", "Rule 14 of this project."),  # KF-RUL-14
        "C9915": ("Project rule 15", "project-rule-15", "Rule 15 of this project."),  # KF-RUL-15
    }


def register(linter):
    """Add the checker to pylint."""
    linter.register_checker(ProjectChecker(linter))
