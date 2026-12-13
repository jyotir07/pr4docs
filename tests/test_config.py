from __future__ import annotations

import pytest
from pydantic import ValidationError

from pr4docs.config import Settings


@pytest.mark.parametrize("value", ["0", "-1"])
def test_max_attempts_below_one_is_refused(monkeypatch, value):
    monkeypatch.setenv("PR4DOCS_MAX_ATTEMPTS", value)

    with pytest.raises(ValidationError):
        Settings()
