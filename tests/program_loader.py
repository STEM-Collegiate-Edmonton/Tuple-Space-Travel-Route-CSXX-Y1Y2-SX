"""Load student functions and run scripts without requiring an entry-point function."""
import builtins
import importlib.util
import sys
from pathlib import Path


class MenuStarted(BaseException):
    """Stop loading definitions when a top-level menu asks for input."""


def load_program(level, monkeypatch, *, direct=False):
    path = Path(__file__).resolve().parents[1] / level / "main.py"
    name = "__main__" if direct else f"student_{level}"
    spec = importlib.util.spec_from_file_location(name, path)
    program = importlib.util.module_from_spec(spec)

    def stop_at_input(prompt=""):
        raise MenuStarted

    with monkeypatch.context() as patch:
        patch.setitem(sys.modules, name, program)
        patch.syspath_prepend(str(path.parent))
        if not direct:
            patch.setattr(builtins, "input", stop_at_input)
        try:
            spec.loader.exec_module(program)
        except MenuStarted:
            pass
        except SystemExit as error:
            if not direct or error.code not in (None, 0):
                raise
    return program
