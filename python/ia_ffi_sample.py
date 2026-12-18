"""Small ctypes wrapper demonstrating allocator ownership across an FFI."""

from __future__ import annotations

import ctypes
import os
import sys
from pathlib import Path


def _library_path() -> Path:
    override = os.environ.get("IA_FFI_SAMPLE_LIB")
    if override:
        return Path(override)
    name = "ia_ffi_sample.dll" if os.name == "nt" else "libia_ffi_sample.dylib"
    if os.name != "nt" and sys.platform != "darwin":
        name = "libia_ffi_sample.so"
    build_dir = Path(__file__).resolve().parents[1] / "build"
    expected = build_dir / name
    if expected.exists():
        return expected
    return next(build_dir.rglob(name), expected)


_lib = ctypes.CDLL(str(_library_path()))
_lib.ia_abi_version.restype = ctypes.c_int
_lib.ia_document_create.argtypes = (ctypes.c_char_p, ctypes.c_size_t)
_lib.ia_document_create.restype = ctypes.c_void_p
_lib.ia_document_data.argtypes = (ctypes.c_void_p,)
_lib.ia_document_data.restype = ctypes.c_void_p
_lib.ia_document_size.argtypes = (ctypes.c_void_p,)
_lib.ia_document_size.restype = ctypes.c_size_t
_lib.ia_document_free.argtypes = (ctypes.c_void_p,)
_lib.ia_document_free.restype = None


class Document:
    """Own a native document and always release it through its creating DLL."""

    def __init__(self, text: str) -> None:
        payload = text.encode("utf-8")
        self._handle = _lib.ia_document_create(payload, len(payload))
        if not self._handle:
            raise MemoryError("native document allocation failed")

    @property
    def text(self) -> str:
        if not self._handle:
            raise RuntimeError("document is closed")
        pointer = _lib.ia_document_data(self._handle)
        size = _lib.ia_document_size(self._handle)
        return ctypes.string_at(pointer, size).decode("utf-8")

    def close(self) -> None:
        if self._handle:
            _lib.ia_document_free(self._handle)
            self._handle = None

    def __enter__(self) -> Document:
        return self

    def __exit__(self, *_exc: object) -> None:
        self.close()


def abi_version() -> int:
    return _lib.ia_abi_version()
