import re

import pytest


@pytest.fixture
def advanced(load_program):
    return load_program("advanced")


@pytest.fixture
def run_search(load_program, monkeypatch, capsys, function):
    def run(destination):
        prompts = []

        def answer(prompt=""):
            assert not prompts, "Prompt for one destination."
            prompts.append(prompt)
            return destination

        monkeypatch.setattr("builtins.input", answer)
        program = load_program("advanced", direct=True)
        function(program, "main")
        assert len(prompts) == 1, "Ask for a destination using input()."
        return capsys.readouterr().out

    return run


@pytest.mark.parametrize("destination", ["Venus", "io"])
def test_destination_search_uses_membership(advanced, function, monkeypatch, capsys, destination):
    details = function(advanced, "get_destination_details")
    membership = function(advanced, "is_on_route")
    route = ("Io", "Callisto")
    calls = []

    def check_membership(route_arg, destination_arg):
        calls.append((route_arg, destination_arg))
        return membership(route_arg, destination_arg)

    monkeypatch.setitem(details.__globals__, "is_on_route", check_membership)
    assert details(route, destination) is None, "Return None for an absent destination."
    assert calls and calls[0] == (route, destination), "Use is_on_route() for the search."
    assert capsys.readouterr().out == ""


def test_destination_search_reports_missing_destination(run_search):
    output = run_search("Venus")
    assert re.search(
        r"\b(?:not|no|missing|absent|outside|unknown|isn.t|couldn.t|doesn.t)\b",
        output,
        re.I,
    ), "Explain that the destination is outside the route."
    assert not re.search(r"\b(?:stops? from|next stop)\b", output, re.I)


@pytest.mark.parametrize(
    ("destination", "expected"),
    [("Io", (0, 2, "Callisto")), ("Callisto", (1, 1, "Ganymede")), ("Ganymede", (2, 0, None))],
)
def test_destination_details(advanced, function, capsys, destination, expected):
    route = ("Io", "Callisto", "Ganymede")
    result = function(advanced, "get_destination_details")(route, destination)
    assert isinstance(result, tuple) and len(result) == 3
    assert type(result[0]) is int and result[0] == expected[0], "Return stops from the start."
    assert type(result[1]) is int and result[1] == expected[1], "Return stops from the end."
    assert result[2] == expected[2], "Return the next destination or None at the final stop."
    assert capsys.readouterr().out == ""


def test_position_and_next_stop_output(run_search, mission_route):
    output = run_search("Mars")
    route_output = "\n".join(mission_route)
    assert route_output in output, "Keep displaying the Basic route in visit order."
    remaining = output.replace(route_output, "", 1)
    assert re.search(r"\b2\b", remaining), "Display the two stops from the start."
    assert re.search(r"\b3\b", remaining), "Display the three stops from the end."
    assert re.search(r"\bnext\b[^\n]*\bEuropa\b", remaining, re.I), "Show Europa as the next stop."


def test_final_stop_output(run_search):
    output = run_search("Neptune Station")
    assert re.search(r"\b5\b", output), "Display the five stops from the start."
    assert re.search(r"\b0\b", output), "Display zero stops from the end."
    assert re.search(r"\b(?:final|last|no next)\b", output, re.I), "Identify the final stop."
    assert not re.search(r"\bNone\b", output), "Report the final stop in words."
