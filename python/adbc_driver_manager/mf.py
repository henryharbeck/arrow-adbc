from typing import TYPE_CHECKING, reveal_type

# Let mypy see the alias from the stub, but avoid importing it at runtime.
if TYPE_CHECKING:
    from _backend import ReturnT  # mypy resolves to A or B
else:
    from typing import Any as ReturnT  # runtime placeholder


class A:
    def __repr__(self) -> str:
        return "A()"


class B:
    def __repr__(self) -> str:
        return "B()"


# Runtime selection
try:
    import pyarrow  # noqa: F401

    _Impl: type[A | B] = A
except Exception:
    _Impl = B


def make() -> "ReturnT":
    return _Impl()


reveal_type(make())
print(type(make()))
