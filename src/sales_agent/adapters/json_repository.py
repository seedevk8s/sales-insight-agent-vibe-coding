from __future__ import annotations

import json
from dataclasses import dataclass
from datetime import datetime
from typing import List

from sales_agent.domain.models import SalesRecord


@dataclass
class SkippedRow:
    line: int
    reason: str


class JsonSalesRepository:
    """JSON 파일에서 매출 레코드를 읽어 `list[SalesRecord]`로 반환한다.

    잘못된 항목은 `skipped`에 `SkippedRow`로 기록한다.
    """

    def __init__(self, path: str) -> None:
        self._path = path
        self.skipped: List[SkippedRow] = []

    def load(self) -> List[SalesRecord]:
        with open(self._path, encoding="utf-8") as f:
            rows = json.load(f)

        self.skipped = []
        records: List[SalesRecord] = []
        for i, row in enumerate(rows):
            try:
                records.append(self._to_record(row))
            except (ValueError, KeyError) as e:
                self.skipped.append(SkippedRow(line=i + 1, reason=str(e)))

        return records

    @staticmethod
    def _to_record(row: dict) -> SalesRecord:
        # 필드 존재 확인 및 변환
        dt = datetime.strptime(str(row["date"]), "%Y-%m-%d").date()
        product = str(row["product"]).strip()
        region = str(row.get("region", "")).strip()
        quantity = int(row["quantity"])
        unit_price = float(row["unit_price"])

        if quantity <= 0:
            raise ValueError("quantity must be > 0")

        return SalesRecord(date=dt, product=product, region=region, quantity=quantity, unit_price=unit_price)


__all__ = ["JsonSalesRepository", "SkippedRow"]
