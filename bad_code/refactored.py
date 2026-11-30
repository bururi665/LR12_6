"""Результат рефакторинга: константы, маленькие функции, понятные имена, именованный результат."""
from collections import Counter, defaultdict
from typing import NamedTuple

BIG_DEAL_FROM = 1_000_000
BIG_DEAL_DISCOUNT = 0.05
STAGE_FACTOR = {"proposal": 0.6, "negotiation": 0.8}
NO_MANAGER = "-"


class Forecast(NamedTuple):
    total: float
    by_stage: dict[str, int]
    by_manager: dict[str, float]


def deal_value(deal: dict) -> float:
    """Вклад сделки в прогноз; для крупных сделок — скидка 5%."""
    stage, amount = deal["stage"], deal["amount"]
    if stage == "won":
        value = amount
    elif stage in STAGE_FACTOR:
        value = amount * STAGE_FACTOR[stage] * deal["probability"] / 100
    else:
        return 0.0
    if amount > BIG_DEAL_FROM:
        value *= 1 - BIG_DEAL_DISCOUNT
    return value


def calc_total(deals: list[dict]) -> float:
    return sum(deal_value(d) for d in deals)


def forecast(deals: list[dict], manager: str | None = None) -> Forecast:
    """Прогноз по сделкам (при необходимости — одного менеджера): сумма, сделки по стадиям, вклад менеджеров."""
    if manager is not None:
        deals = [d for d in deals if d.get("manager") == manager]
    by_manager: defaultdict[str, float] = defaultdict(float)
    for deal in deals:
        if (value := deal_value(deal)) > 0:
            by_manager[deal.get("manager", NO_MANAGER)] += value
    return Forecast(calc_total(deals), dict(Counter(d["stage"] for d in deals)), dict(by_manager))
