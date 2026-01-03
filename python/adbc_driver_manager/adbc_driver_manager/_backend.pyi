from typing import TypeAlias

try:
    import pyarrow  # type: ignore[import-untyped]  # noqa: F401
except Exception:
    from mf import B as _T
else:
    from mf import A as _T

ReturnT: TypeAlias = _T
