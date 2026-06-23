from __future__ import annotations

from collections import defaultdict
from typing import Iterable

from sales_agent.domain.models import AnalysisResult
from sales_agent.usecases.ports import SalesRepository


class AnalyzeSalesUseCase:
    """매출 레코드 목록을 받아 총매출·상위상품·월별매출을 집계한다.

    내부 구현은 읽기 쉽도록 작은 책임 단위로 분리되어 있다.
    """

    def __init__(self, repo: SalesRepository) -> None:
        self._repo = repo

    def _month_key(self, date) -> str:
        return f"{date.year:04d}-{date.month:02d}"

    def _accumulate(self, records: Iterable) -> tuple[float, dict, dict]:
        """레코드 목록을 순회하며 총매출, 월별 매출, 상품별 매출을 누적한다."""
        total_revenue = 0.0
        revenue_by_month: dict[str, float] = {}
        revenue_by_product: dict[str, float] = defaultdict(float)

        for r in records:
            rev = self._revenue_of(r)
            total_revenue += rev

            key = self._month_key(r.date)
            revenue_by_month[key] = revenue_by_month.get(key, 0.0) + rev

            revenue_by_product[str(r.product)] += rev

        return total_revenue, revenue_by_month, revenue_by_product

    def _revenue_of(self, record) -> float:
        """한 레코드의 매출(수량 × 단가)을 계산해 반환한다."""
        qty = int(record.quantity)
        price = float(record.unit_price)
        return qty * price

    def execute(self) -> AnalysisResult:
        records = list(self._repo.load() or [])
        if not records:
            raise ValueError("분석할 매출 레코드가 없습니다.")

        total_revenue, by_month, product_rev = self._accumulate(records)

        # 상위상품: (product, revenue) 내림차순
        top_products = sorted(product_rev.items(), key=lambda x: x[1], reverse=True)

        return AnalysisResult(total_revenue=total_revenue, by_month=by_month, top_products=top_products)


__all__ = ["AnalyzeSalesUseCase"]
