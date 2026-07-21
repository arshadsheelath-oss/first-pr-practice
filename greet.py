def greet(name):
    """Return a friendly greeting for name."""
    return f"Hello, {name}!"


def shout(name):
    """Return an enthusiastic, all-caps greeting for name."""
    return greet(name).upper()
