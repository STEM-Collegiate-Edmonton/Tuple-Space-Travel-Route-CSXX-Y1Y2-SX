from collections import defaultdict
from pathlib import Path
import runpy

import pytest


ROOT = Path(__file__).resolve().parents[1]
MISSION_ROUTE = ("Earth", "Luna Station", "Mars", "Europa", "Titan", "Neptune Station")

BASIC_CRITERIA = {
    "Tuple Usage": (3, ("test_tuple_usage",)),
    "Index Access": (3, ("test_index_access", "test_basic_program_output")),
    "Tuple Length": (3, ("test_tuple_length", "test_basic_program_output")),
    "Traversing the Tuple": (4, ("test_traversing_the_tuple", "test_basic_program_output")),
    "Membership Check": (3, ("test_membership_check", "test_basic_program_output")),
}

ADVANCED_CRITERIA = {
    "Destination Search": (
        1,
        ("test_destination_search_uses_membership", "test_destination_search_reports_missing_destination"),
    ),
    "Position from Start": (
        1,
        ("test_destination_details", "test_position_and_next_stop_output", "test_final_stop_output"),
    ),
    "Position from End": (
        1,
        ("test_destination_details", "test_position_and_next_stop_output", "test_final_stop_output"),
    ),
    "Next Stop": (
        1,
        ("test_destination_details", "test_position_and_next_stop_output", "test_final_stop_output"),
    ),
}


@pytest.hookimpl(wrapper=True)
def pytest_runtest_makereport(item, call):
    report = yield
    if report.failed and report.when in ("setup", "call"):
        suites = {
            "test_basic.py": ("Basic", BASIC_CRITERIA),
            "test_advanced.py": ("Advanced", ADVANCED_CRITERIA),
        }
        if item.path.name in suites:
            level, criteria = suites[item.path.name]
            for criterion, (marks, test_names) in criteria.items():
                if item.originalname in test_names:
                    unit = "mark" if marks == 1 else "marks"
                    report.sections.append(("RUBRIC", f"{level} — {criterion} ({marks} {unit})"))
    return report


def pytest_terminal_summary(terminalreporter):
    failures_by_criterion = defaultdict(set)
    for outcome in ("failed", "error"):
        for report in terminalreporter.stats.get(outcome, ()):
            for section, criterion in report.sections:
                if section == "RUBRIC":
                    failures_by_criterion[criterion].add(report.nodeid)

    if failures_by_criterion:
        terminalreporter.section("Rubric criteria to review")
        for criterion, cases in sorted(failures_by_criterion.items()):
            terminalreporter.write_line(criterion)
            for case in sorted(cases):
                terminalreporter.write_line(f"  {case}")


@pytest.fixture
def load_program(monkeypatch):
    def unexpected_input(prompt=""):
        pytest.fail("Importing the program should not prompt for input.")

    monkeypatch.setattr("builtins.input", unexpected_input)

    def load(level, direct=False):
        return runpy.run_path(
            str(ROOT / level / "main.py"),
            run_name="__main__" if direct else f"student_{level}",
        )

    return load


@pytest.fixture
def function():
    def get(program, name):
        candidate = program.get(name)
        assert callable(candidate), f"Define the required {name}() function."
        return candidate

    return get


@pytest.fixture
def mission_route():
    return MISSION_ROUTE
