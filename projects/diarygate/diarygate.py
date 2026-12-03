"""diarygate — the diary and the diff must name the same files."""
from __future__ import annotations


def gate(declared: list[str], touched: list[str]) -> None:
    if any(not name.strip() for name in declared + touched):
        raise ValueError("blank file name")
    extra = sorted(set(touched) - set(declared))
    missing = sorted(set(declared) - set(touched))
    if extra or missing:
        raise RuntimeError(f"extra={extra} missing={missing}")
