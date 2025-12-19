# rathunt_core/tickloop/types_norm.py
from __future__ import annotations

from dataclasses import dataclass
from typing import Literal, Optional
import time

InstrumentType = Literal["INDEX_FUT", "INDEX_OPT", "INDEX_SPOT", "STOCK", "UNKNOWN"]


@dataclass(frozen=True)
class InstrumentProfile:
    index_id: str                     # NIFTY/BANKNIFTY/SENSEX
    instrument_type: InstrumentType   # INDEX_FUT / INDEX_OPT / ...
    symbol: str
    liquidity_tier: str = "A"
    phase1_trade_allowed: bool = True
    auto_mode_allowed: bool = True


@dataclass(frozen=True)
class NormalizedTick:
    ts: float
    profile: InstrumentProfile

    ltp: float
    bid: Optional[float] = None
    ask: Optional[float] = None

    volume: Optional[float] = None
    oi: Optional[float] = None
    iv: Optional[float] = None

    @staticmethod
    def now(profile: InstrumentProfile, ltp: float, bid: float | None = None, ask: float | None = None) -> "NormalizedTick":
        return NormalizedTick(ts=time.time(), profile=profile, ltp=ltp, bid=bid, ask=ask)