import re

import pytest


@pytest.fixture
def advanced(load_program):
    return load_program("advanced")


@pytest.fixture
def run_menu(load_program, monkeypatch, capsys):
    def run(*responses):
        pending = iter(responses)
        screens = []

        def answer(prompt=""):
            screens.append(capsys.readouterr().out + str(prompt))
            try:
                return next(pending)
            except StopIteration:
                pytest.fail(f"The program asked for unexpected input: {prompt}")

        monkeypatch.setattr("builtins.input", answer)
        load_program("advanced", direct=True)
        assert list(pending) == [], "Continue to accept menu choices until the user exits."
        return screens

    return run


@pytest.fixture
def run_search(run_menu):
    def run(destination):
        return run_menu("1", destination, "2")[2]

    return run


def test_menu_controls(run_menu):
    screens = run_menu("1", "Mars", "1", "Earth", "2")
    for menu in screens[::2]:
        assert re.search(r"\b(?:look\s*up|search|find|lookup)\b", menu, re.I)
        assert re.search(r"\b(?:exit|quit)\b", menu, re.I)


def test_destination_search(advanced, function, monkeypatch):
    details = function(advanced, "get_destination_details")
    route = ("Io", "Callisto")
    calls = []

    def check_membership(route_arg, destination_arg):
        calls.append((route_arg, destination_arg))
        return destination_arg in route_arg

    monkeypatch.setitem(details.__globals__, "is_on_route", check_membership)
    for missing in ("Venus", "io"):
        assert details(route, missing) is None, "Return None for an absent destination."
        assert (route, missing) in calls, "Use is_on_route() to check for membership."


@pytest.fixture
def lookup(advanced, function, monkeypatch):
    details = function(advanced, "get_destination_details")
    monkeypatch.setitem(details.__globals__, "is_on_route", lambda route, destination: destination in route)
    route = ("Io", "Callisto", "Ganymede")

    def field(destination, index):
        result = details(route, destination)
        assert isinstance(result, tuple) and len(result) == 3, "Return a tuple with three values."
        return result[index]

    return field


def test_position_from_start(lookup):
    for index, destination in enumerate(("Io", "Callisto", "Ganymede")):
        assert lookup(destination, 0) == index


def test_position_from_end(lookup):
    for index, destination in enumerate(("Ganymede", "Callisto", "Io")):
        assert lookup(destination, 1) == index


def test_next_stop(lookup):
    for destination, expected in (("Io", "Callisto"), ("Callisto", "Ganymede"), ("Ganymede", None)):
        assert lookup(destination, 2) == expected


def test_found_destination_output(run_search):
    output = run_search("Mars")
    assert "Mars" in output and "Europa" in output
    assert re.search(r"\b2\b", output) and re.search(r"\b3\b", output), "Show both stop counts."


def test_missing_destination_output(run_search):
    output = run_search("Venus")
    assert re.search(r"\b(?:not|no|missing|absent|outside|unknown|isn.t|couldn.t|doesn.t)\b", output, re.I), (
        "Explain that the destination is outside the route."
    )


def test_final_stop_output(run_search):
    output = run_search("Neptune Station")
    assert re.search(r"\b(?:final|last|no next|end of)\b", output, re.I), "Identify the final stop."


def test_out_of_range_menu_choice(run_menu):
    initial, retry = run_menu("99", "2")
    assert retry.strip() and retry.strip() != initial.strip(), "Explain the out-of-range choice."


def test_non_numeric_menu_choice(run_menu):
    initial, retry = run_menu("hello", "2")
    assert retry.strip() and retry.strip() != initial.strip(), "Explain the non-numeric menu choice."
