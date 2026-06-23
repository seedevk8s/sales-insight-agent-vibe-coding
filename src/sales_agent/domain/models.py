from __future__ import annotations

import dataclasses
from dataclasses import dataclass
from typing import Dict, List, Tuple


@dataclass(frozen=True)
class AnalysisResult:
    """분석 결과의 최소 표현: 총매출과 월별 집계, 선택적 상위상품 목록."""

    total_revenue: float
    by_month: Dict[str, float]
    top_products: List[Tuple[str, float]] = dataclasses.field(default_factory=list)


__all__ = ["AnalysisResult"]
