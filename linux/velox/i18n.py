from __future__ import annotations


class Translator:
    """Velox is English-only: labels pass through unchanged. Views keep calling it so
    presentation text stays in one place."""

    def __call__(self, value: str) -> str:
        return value
