from fastapi import APIRouter

from pydantic import BaseModel

router = APIRouter(prefix="/api/currency", tags=["currency"])

RATES = {
    "rub": {"label": "₽", "rate": 1.0},
    "kzt": {"label": "₸", "rate": 5.0},
    "usd": {"label": "$", "rate": 0.011},
}


class CurrencyOut(BaseModel):
    code: str
    label: str
    rate: float


@router.get("", response_model=list[CurrencyOut])
async def get_currencies():
    return [CurrencyOut(code=k, **v) for k, v in RATES.items()]
