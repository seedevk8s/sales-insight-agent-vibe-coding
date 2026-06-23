from __future__ import annotations

import json
import datetime
from pathlib import Path

from sales_agent.adapters.json_repository import JsonSalesRepository


def _write_json(path: Path, data) -> Path:
    path.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
    return path


def test_json_repository_loads_valid_records(tmp_path: Path) -> None:
    """정상 JSON 항목이 SalesRecord 목록으로 적재되는지 검증한다."""
    data = [
        {"date": "2024-01-01", "product": "A", "region": "Seoul", "quantity": 2, "unit_price": 100.0},
        {"date": "2024-02-01", "product": "B", "region": "Busan", "quantity": 1, "unit_price": 200.0},
    ]

    p = tmp_path / "data.json"
    _write_json(p, data)

    repo = JsonSalesRepository(str(p))
    records = repo.load()

    assert len(records) == 2
    # 날짜가 date 객체로 파싱되는지 확인
    assert records[0].date == datetime.date(2024, 1, 1)
    assert records[0].product == "A"
    assert records[1].product == "B"


def test_json_repository_skips_invalid_quantity(tmp_path: Path) -> None:
    """quantity가 잘못된 항목은 skipped에 기록되고, 정상 항목만 반환되는지 검증한다."""
    data = [
        {"date": "2024-01-01", "product": "A", "region": "Seoul", "quantity": 2, "unit_price": 100.0},
        {"date": "2024-01-02", "product": "BadQty", "region": "Seoul", "quantity": "NaN", "unit_price": 50.0},
        {"date": "2024-01-03", "product": "NegQty", "region": "Seoul", "quantity": -5, "unit_price": 10.0},
    ]

    p = tmp_path / "data2.json"
    _write_json(p, data)

    repo = JsonSalesRepository(str(p))
    records = repo.load()

    # 정상 항목 1개만 적재되어야 한다
    assert len(records) == 1

    # skipped에 잘못된 항목이 2건 기록되어야 한다
    assert hasattr(repo, "skipped")
    assert len(repo.skipped) == 2
    for s in repo.skipped:
        assert hasattr(s, "line") and hasattr(s, "reason")
