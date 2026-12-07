"""Backports that keep SimOps Lab running on Python 3.10."""

import enum
from datetime import timezone

UTC = timezone.utc

if hasattr(enum, "StrEnum"):
    StrEnum = enum.StrEnum
else:

    class StrEnum(str, enum.Enum):
        """Python 3.10 equivalent of enum.StrEnum: members are strings and print as their value."""

        def __str__(self) -> str:
            return str(self.value)

        def __format__(self, format_spec: str) -> str:
            return str.__format__(str(self.value), format_spec)

        @staticmethod
        def _generate_next_value_(name, start, count, last_values):
            return name.lower()


__all__ = ["UTC", "StrEnum"]
