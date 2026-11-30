"""Бизнес-логика предметной области (без обращения к БД — легко тестировать)."""
STAGE_WEIGHT = {
    "lead": 0.1,
    "qualified": 0.3,
    "proposal": 0.6,
    "negotiation": 0.8,
}


def weighted_amount(amount: float, stage: str, probability: int) -> float:
    """Ожидаемая выручка по сделке: won = вся сумма, lost = 0, иначе сумма × вес этапа × вероятность."""
    if stage == "won":
        return round(amount, 2)
    if stage == "lost":
        return 0.0
    weight = STAGE_WEIGHT.get(stage)
    if weight is None:
        raise ValueError(f"unknown stage: {stage}")
    return round(amount * weight * probability / 100, 2)


def forecast(deals: list[tuple[float, str, int]]) -> float:
    return round(sum(weighted_amount(a, s, p) for a, s, p in deals), 2)
