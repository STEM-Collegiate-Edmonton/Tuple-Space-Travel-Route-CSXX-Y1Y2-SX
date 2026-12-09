from pathlib import Path

import pytest

from program_loader import load_program as load_script


MISSION_ROUTE = ("Earth", "Luna Station", "Mars", "Europa", "Titan", "Neptune Station")

RUBRIC = {
    "basic": {
        "Tuple Usage": (2, ('test_tuple_usage',)),
        "Index Access": (3, ('test_index_access',)),
        "Tuple Length": (3, ('test_tuple_length',)),
        "Traversing the Tuple": (3, ('test_traversing_the_tuple',)),
        "Membership Check": (3, ('test_membership_check',)),
        "Basic Program Output": (2, ('test_basic_program_output',)),
    },
    "advanced": {
        "Menu Controls": (1, ("test_menu_controls",)),
        "Data Structure Manipulation": (1, (
            "test_destination_search", "test_position_from_start", "test_position_from_end",
            "test_next_stop", "test_found_destination_output", "test_final_stop_output",
        )),
        "Input Validation": (1, ("test_missing_destination_output", "test_out_of_range_menu_choice")),
        "Error Handling": (1, ("test_non_numeric_menu_choice",)),
    },
}


def rubric_key(nodeid):
    path, _, test = nodeid.partition("::")
    return Path(path).stem.removeprefix("test_"), test.partition("[")[0]


@pytest.hookimpl(wrapper=True)
def pytest_runtest_makereport(item, call):
    report = yield
    level, test = rubric_key(item.nodeid)
    if report.failed:
        for title, (marks, tests) in RUBRIC.get(level, {}).items():
            if test in tests:
                unit = "mark" if marks == 1 else "marks"
                report.sections.append(("RUBRIC", f"{level.title()} — {title} ({marks} {unit})"))
    return report


@pytest.hookimpl(wrapper=True, tryfirst=True)
def pytest_terminal_summary(terminalreporter):
    result = yield
    reports = {}
    for outcome in ("passed", "failed", "error", "skipped", "xfailed", "xpassed"):
        for report in terminalreporter.stats.get(outcome, ()):
            reports.setdefault(rubric_key(report.nodeid), []).append(report)

    deselected = {rubric_key(item.nodeid) for item in terminalreporter.stats.get("deselected", ())}
    terminalreporter.section("RUBRIC")
    for level, criteria in RUBRIC.items():
        if not any(key[0] == level for key in reports):
            continue
        terminalreporter.write_line(level.title())
        earned = 0
        available = 0
        complete_suite = True
        for title, (marks, tests) in criteria.items():
            keys = [(level, test) for test in tests]
            cases = [report for key in keys for report in reports.get(key, ())]
            available += marks
            if not cases or any(key not in reports or key in deselected for key in keys):
                complete_suite = False
                terminalreporter.write_line(f"  INCOMPLETE  {title}: —/{marks}")
                continue
            passed = all(report.passed and not getattr(report, "wasxfail", False) for report in cases)
            points = marks if passed else 0
            earned += points
            status = "PASS" if passed else "REVIEW"
            terminalreporter.write_line(f"  {status}  {title}: {points:g}/{marks:g}")
        if complete_suite:
            terminalreporter.write_line(f"  {level.title()} total: {earned:g}/{available:g}")
    return result


@pytest.fixture
def load_program(monkeypatch, capsys):
    def load(level, direct=False):
        program = load_script(level, monkeypatch, direct=direct)
        if not direct:
            capsys.readouterr()
        return vars(program)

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
