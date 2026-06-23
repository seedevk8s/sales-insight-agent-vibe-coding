from __future__ import annotations

import dataclasses
from dataclasses import dataclass
from typing import Dict, List, Tuple
from datetime import date


@dataclass(frozen=True)
class AnalysisResult:
    """분석 결과의 최소 표현: 총매출과 월별 집계, 선택적 상위상품 목록."""

    total_revenue: float
    by_month: Dict[str, float]
    top_products: List[Tuple[str, float]] = dataclasses.field(default_factory=list)

    @property
    def peak_month(self) -> str | None:
        """`by_month`에서 매출이 가장 높은 월(YYYY-MM)을 반환한다. 비어 있으면 `None`을 반환한다."""
        if not self.by_month:
            return None
        return max(self.by_month.items(), key=lambda kv: kv[1])[0]


@dataclass(frozen=True)
class SalesRecord:
    """매출 레코드 엔티티: 날짜·상품·지역·수량·단가를 표현한다."""

    date: date
    product: str
    region: str
    quantity: int
    unit_price: float


__all__ = ["AnalysisResult", "SalesRecord"]
