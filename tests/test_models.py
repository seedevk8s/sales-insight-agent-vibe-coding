from __future__ import annotations

from sales_agent.domain.models import AnalysisResult


def test_peak_month_returns_month_with_max_revenue() -> None:
    """by_month이 주어지면 최고 매출 월(YYYY-MM)을 반환하는지 검증한다."""
    by_month = {"2024-01": 100.0, "2024-02": 300.0, "2023-12": 200.0}
    result = AnalysisResult(total_revenue=600.0, by_month=by_month, top_products=[])

    # 구현 전에는 실패해야 하는 Red 테스트
    assert hasattr(result, "peak_month")
    assert result.peak_month == "2024-02"


def test_peak_month_returns_none_for_empty_by_month() -> None:
    """by_month가 비어 있으면 None을 반환하는지 검증한다."""
    result = AnalysisResult(total_revenue=0.0, by_month={}, top_products=[])
    assert result.peak_month is None
