import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
from ia_ffi_sample import Document, abi_version


def test_abi_version() -> None:
    assert abi_version() == 1


def test_utf8_round_trip_and_context_manager() -> None:
    with Document("área segura — hello") as document:
        assert document.text == "área segura — hello"


def test_close_is_idempotent_and_prevents_use_after_free() -> None:
    document = Document("owned by native library")
    document.close()
    document.close()
    with pytest.raises(RuntimeError):
        _ = document.text
