# Tuple Space Travel Route

## Basic Premise

A spacecraft follows a fixed travel route. Store the destinations in a tuple so their order stays fixed throughout the mission. Write a program using functions in the `basic` directory to read the route and display information about it.

Use the provided tuple exactly as shown. Your functions should use the route passed to them so they can also work with other non-empty tuples of destination names.

```python
mission_route = (
    "Earth",
    "Luna Station",
    "Mars",
    "Europa",
    "Titan",
    "Neptune Station"
)
```

## Basic Requirements

Use the function names and parameters shown below. A function's return value and its printed output are listed separately in each example.

### `get_route_endpoints(route)`

| Input | Process | Output |
|---|---|---|
| `route` (non-empty `tuple` of strings) | Use indexing to read the first and last destinations. | A `tuple` containing the first destination followed by the last destination. |

| Function call | Printed output | Return value |
|---|---|---|
| `get_route_endpoints(mission_route)` | — | `("Earth", "Neptune Station")` |

### `count_destinations(route)`

| Input | Process | Output |
|---|---|---|
| `route` (`tuple`) | Use `len()` to count the destinations. | The number of destinations (`int`). |

| Function call | Printed output | Return value |
|---|---|---|
| `count_destinations(mission_route)` | — | `6` |

### `display_route(route)`

| Input | Process | Output |
|---|---|---|
| `route` (`tuple` of strings) | Use a `for` loop to visit the destinations in tuple order. | Prints one destination per line. Returns `None`. |

The call `display_route(mission_route)` prints the following output.

```text
Earth
Luna Station
Mars
Europa
Titan
Neptune Station
```

### `is_on_route(route, destination)`

| Input | Process | Output |
|---|---|---|
| `route` (`tuple` of strings), `destination` (`str`) | Use `in` to check whether the destination is in the tuple. | `True` if the destination is on the route or `False` otherwise. |

| Function call | Printed output | Return value |
|---|---|---|
| `is_on_route(mission_route, "Europa")` | — | `True` |
| `is_on_route(mission_route, "Venus")` | — | `False` |

### Running the Basic Program

In `main()`, call each Basic function with `mission_route`. Print the first and last destinations and the number of destinations. Display the route in order and use `is_on_route()` to report whether Europa is included. Run `main()` when the file is run directly so the functions can also be imported on their own.

> Fully completing the Basic Requirements earns **16/20 marks, or 80%**.

## Basic Assessment — 16 Marks

| Assessment Item | Criteria | Marks |
|---|---|---:|
| Tuple Usage | Uses the provided tuple and passes it to the required functions. | 3 |
| Index Access | Uses indexing to return the first and last destinations and displays both in `main()`. | 3 |
| Tuple Length | Uses `len()` to return the number of destinations and displays the count in `main()`. | 3 |
| Traversing the Tuple | Uses a `for` loop to display every destination in order. | 4 |
| Membership Check | Uses `in` to return a Boolean and uses the result to report whether Europa is on the route. | 3 |
| | **Total** | **16** |

## Advanced Premise

Extend your Basic program in the  `advanced` directory so a user can look up a destination on the fixed route. You may start by copying your completed Basic program.

## Advanced Requirements

### `get_destination_details(route, destination)`

| Input | Process | Output |
|---|---|---|
| `route` (`tuple` of strings), `destination` (`str`) | Call `is_on_route()` first. For a match, use the destination's position and the length of the route to determine the stops from each end. Read the next destination if there is one. | A tuple containing the stops from the start (`int`), stops from the end (`int`), and next destination (`str` or `None` at the final stop). Return `None` for a destination outside the route. |

| Function call | Printed output | Return value |
|---|---|---|
| `get_destination_details(mission_route, "Earth")` | — | `(0, 5, "Luna Station")` |
| `get_destination_details(mission_route, "Mars")` | — | `(2, 3, "Europa")` |
| `get_destination_details(mission_route, "Neptune Station")` | — | `(5, 0, None)` |
| `get_destination_details(mission_route, "Venus")` | — | `None` |

### Looking Up a Destination

Keep the Basic output. Then use `input()` in `main()` to ask for one destination and pass the answer to `get_destination_details()`. Match the spelling and capitalization in the route. For a match, confirm that the destination is on the route, display both stop counts, and show either the next destination or a final-stop message. If the function returns `None`, tell the user that the destination is outside the route.

A search for `Mars` could display the following output.

```text
Mars is part of the mission route.
Stops from start: 2
Stops from end: 3
Next stop: Europa
```

A search for `Neptune Station` could display the following output.

```text
Neptune Station is part of the mission route.
Stops from start: 5
Stops from end: 0
This is the final stop of the journey.
```

## Advanced Assessment — 4 Marks

| Assessment Item | Criteria | Marks |
|---|---|---:|
| Destination Search | Prompts for a destination, reuses the membership function, and handles a destination outside the route. | 1 |
| Position from Start | Returns and displays the correct number of stops from the start. | 1 |
| Position from End | Returns and displays the correct number of stops from the end. | 1 |
| Next Stop | Returns and displays the next destination when one exists and handles the final stop. | 1 |
| | **Total** | **4** |

## Testing Before Submission

Use pytest to check your programs before submitting.

You can install `pytest` again for this project with:
```text
pip install pytest
```
You can run your project tests with
```text
pytest tests
```

To run one suite from the assignment folder, use `pytest tests/test_basic.py` for Basic or `pytest tests/test_advanced.py` for Advanced. If a test fails, read the failure message and the rubric criterion it lists.