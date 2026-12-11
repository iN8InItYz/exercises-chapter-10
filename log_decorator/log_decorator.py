"""Log decorator."""

from functools import wraps
from logging import info


def log_call(func):
    """Log function call."""
    wraps(func)

    def fn(*args, **kwargs):
        """Return fn."""
        arguments = [repr(arg) for arg in args] + [f"{key}={repr(kwargs[key])}"
                                                   for key in kwargs]
        message = f"Calling: {func.__name__}(" + ", ".join(arguments) + ")"
        info(message)
        return func(*args, **kwargs)
    return fn
