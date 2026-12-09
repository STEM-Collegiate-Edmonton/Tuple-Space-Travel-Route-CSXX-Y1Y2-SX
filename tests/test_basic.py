import re

import pytest


@pytest.fixture
def basic(load_program):
    return load_program("basic")


def test_tuple_usage(basic, mission_route):
    assert type(basic.get("mission_route")) is tuple
    assert basic["mission_route"] == mission_route


@pytest.mark.parametrize("route", [("Io", "Ganymede", "Callisto"), ("Io",)])
def test_index_access(basic, function, route):
    assert function(basic, "get_route_endpoints")(route) == (route[0], route[-1])


@pytest.mark.parametrize("route", [(), ("Io",), ("Io", "Ganymede", "Callisto")])
def test_tuple_length(basic, function, route):
    count = function(basic, "count_destinations")(route)
    assert type(count) is int
    assert count == len(route)


def test_traversing_the_tuple(basic, function, capsys):
    route = ("Io", "Callisto", "Io", "Ganymede")
    assert function(basic, "display_route")(route) is None
    lines = [line.strip() for line in capsys.readouterr().out.splitlines() if line.strip()]
    assert len(lines) >= len(route)
    assert any(all(destination in line for destination, line in zip(route, lines[i:]))
               for i in range(len(lines) - len(route) + 1)), "Display destinations in visit order."


@pytest.mark.parametrize(
    ("destination", "expected"), [("Io", True), ("io", False), ("Europa", False)]
)
def test_membership_check(basic, function, destination, expected):
    assert function(basic, "is_on_route")(("Io", "Callisto"), destination) is expected


def test_basic_program_output(load_program, mission_route, capsys):
    load_program("basic", direct=True)
    output = capsys.readouterr().out
    for destination in (mission_route[0], mission_route[-1], "Europa"):
        assert destination in output, f"Show {destination} when the program runs."
    assert re.search(r"\b6\b", output), "Display the total number of destinations."
