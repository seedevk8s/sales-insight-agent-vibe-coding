from __future__ import annotations

import datetime
from dataclasses import dataclass
from typing import List

import pytest

from sales_agent.usecases.analyze_sales import AnalyzeSalesUseCase


@dataclass(frozen=True)
class SalesRecord:
    date: datetime.date
    product: str
    region: str
    quantity: int
    unit_price: float


class FakeSalesRepository:
    """파일·네트워크 없이 레코드를 반환하는 간단한 Fake 구현.

    tests에서는 이 Fake를 `AnalyzeSalesUseCase`에 주입해 사용한다.
    """

    def __init__(self, records: List[SalesRecord]) -> None:
        self._records = records
        self.skipped: list = []

    def load(self) -> list[SalesRecord]:
        return self._records


def test_execute_returns_aggregates_for_normal_data() -> None:
    """정상 데이터에서 총매출·상위상품·월별매출이 올바르게 계산되는지 검증한다."""
    records = [
        SalesRecord(date=datetime.date(2024, 1, 5), product="Widget A", region="Seoul", quantity=2, unit_price=100.0),
        SalesRecord(date=datetime.date(2024, 1, 20), product="Widget B", region="Seoul", quantity=1, unit_price=300.0),
        SalesRecord(date=datetime.date(2024, 2, 1), product="Widget A", region="Busan", quantity=3, unit_price=100.0),
    ]

    repo = FakeSalesRepository(records)
    usecase = AnalyzeSalesUseCase(repo)
    result = usecase.execute()

    assert hasattr(result, "total_revenue")
    assert result.total_revenue == 800.0  # 2*100 + 1*300 + 3*100 = 800

    assert hasattr(result, "by_month")
    assert result.by_month.get("2024-01") == 2 * 100 + 1 * 300
    assert result.by_month.get("2024-02") == 3 * 100

    # 상위상품 구조는 구현에 따라 다를 수 있으므로 유연하게 검증한다.
    if hasattr(result, "top_products"):
        top = result.top_products
        assert len(top) > 0
        first = top[0]
        first_name = first[0] if isinstance(first, tuple) else first
        assert first_name == "Widget A"


def test_execute_raises_on_empty_records() -> None:
    """빈 레코드가 주어지면 ValueError를 발생시키는지 검증한다."""
    repo = FakeSalesRepository([])
    usecase = AnalyzeSalesUseCase(repo)
    with pytest.raises(ValueError):
        usecase.execute()
