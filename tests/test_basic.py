import re

import pytest


@pytest.fixture
def basic(load_program):
    return load_program("basic")


def test_tuple_usage(basic, mission_route, capsys):
    assert type(basic.get("mission_route")) is tuple
    assert basic["mission_route"] == mission_route
    assert capsys.readouterr().out == "", "Importing Basic should not display output."


@pytest.mark.parametrize("route", [("Io", "Ganymede", "Callisto"), ("Io",)])
def test_index_access(basic, function, capsys, route):
    assert function(basic, "get_route_endpoints")(route) == (route[0], route[-1])
    assert capsys.readouterr().out == ""


@pytest.mark.parametrize("route", [(), ("Io",), ("Io", "Ganymede", "Callisto")])
def test_tuple_length(basic, function, capsys, route):
    count = function(basic, "count_destinations")(route)
    assert type(count) is int
    assert count == len(route)
    assert capsys.readouterr().out == ""


def test_traversing_the_tuple(basic, function, capsys):
    route = ("Io", "Callisto", "Io", "Ganymede")
    assert function(basic, "display_route")(route) is None
    assert capsys.readouterr().out.splitlines() == list(route)


@pytest.mark.parametrize(
    ("destination", "expected"), [("Io", True), ("io", False), ("Europa", False)]
)
def test_membership_check(basic, function, capsys, destination, expected):
    assert function(basic, "is_on_route")(("Io", "Callisto"), destination) is expected
    assert capsys.readouterr().out == ""


def test_basic_program_output(load_program, function, mission_route, capsys):
    program = load_program("basic", direct=True)
    function(program, "main")
    lines = capsys.readouterr().out.splitlines()
    route_lines = list(mission_route)
    route_start = next(
        (i for i in range(len(lines)) if lines[i:i + len(route_lines)] == route_lines),
        None,
    )
    assert route_start is not None, "Display each destination in route order."
    summary = "\n".join(lines[:route_start] + lines[route_start + len(route_lines):])
    for destination in (mission_route[0], mission_route[-1], "Europa"):
        assert destination in summary, f"Report {destination} outside the route listing."
    assert re.search(r"\b6\b", summary), "Display the number of destinations."
