import contextlib
from contextvars import ContextVar

_tip_tracking = ContextVar("tip_tracking", default=False)


def set_tip_tracking(enabled: bool):
  """Set tracking for this context and tasks created in it."""
  _tip_tracking.set(enabled)


def does_tip_tracking() -> bool:
  """Return the current context's tracking policy."""
  return _tip_tracking.get()


@contextlib.contextmanager
def no_tip_tracking():
  """Temporarily disable tracking in this context."""
  token = _tip_tracking.set(False)
  try:
    yield
  finally:
    _tip_tracking.reset(token)
