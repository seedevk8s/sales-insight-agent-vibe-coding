from __future__ import annotations

from typing import Protocol, List


class SalesRepository(Protocol):
    """유스케이스가 의존하는 추상 포트: 레코드 목록을 반환한다."""

    def load(self) -> List:
        ...


__all__ = ["SalesRepository"]
