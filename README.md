# Safe ownership across a Python/C++ FFI

This standalone sample demonstrates one rule: memory allocated by a native
library is released by that same library through its exported `*_free()` API.
Python owns an opaque handle and never calls the C runtime allocator directly.

The C ABI exposes a version number and explicit byte lengths. The Python
wrapper uses UTF-8, supports context-manager cleanup, makes `close()` safe to
call more than once, and rejects reads after close.

## Build and test

```sh
cmake -S . -B build -DCMAKE_BUILD_TYPE=Release
cmake --build build --config Release
```

The tests use `pytest` (the only test-time dependency). If CMake placed the
shared library somewhere other than `build/`, set `IA_FFI_SAMPLE_LIB` to its
path, then run:

```sh
python -m pip install pytest
PYTHONPATH=python python -m pytest -q
```

CI builds and runs the tests on Windows and Ubuntu. The sample has no runtime
Python dependencies. It is an ownership demonstration, not a JSON parser or a
security boundary for untrusted native libraries.
