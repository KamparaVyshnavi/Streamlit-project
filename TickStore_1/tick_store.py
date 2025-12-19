
# from __future__ import annotations
# from dataclasses import dataclass, field
# from threading import RLock
# from typing import Any, Dict, Optional
# import time


# @dataclass
# class TickStore:
#     """
#     Thread-safe in-memory store for latest data per symbol.
#     Keeps only the latest snapshot (fast + light).
#     """
#     _lock: RLock = field(default_factory=RLock, init=False)
#     trade: Dict[str, Dict[str, Any]] = field(default_factory=dict)
#     bidask: Dict[str, Dict[str, Any]] = field(default_factory=dict)
#     greeks: Dict[str, Dict[str, Any]] = field(default_factory=dict)
#     updated_at: Dict[str, float] = field(default_factory=dict)

#     def _touch(self, symbol: str) -> None:
#         self.updated_at[symbol] = time.time()

#     def update_trade(self, symbol: str, payload: Dict[str, Any]) -> None:
#         with self._lock:
#             self.trade[symbol] = payload
#             self._touch(symbol)

#     def update_bidask(self, symbol: str, payload: Dict[str, Any]) -> None:
#         with self._lock:
#             self.bidask[symbol] = payload
#             self._touch(symbol)

#     def update_greeks(self, symbol: str, payload: Dict[str, Any]) -> None:
#         with self._lock:
#             self.greeks[symbol] = payload
#             self._touch(symbol)

#     def snapshot(self, symbol: str) -> Dict[str, Any]:
#         """
#         Unified view: trade + bidask + greeks + last_update_ts
#         """
#         with self._lock:
#             return {
#                 "symbol": symbol,
#                 "trade": self.trade.get(symbol),
#                 "bidask": self.bidask.get(symbol),
#                 "greeks": self.greeks.get(symbol),
#                 "updated_at": self.updated_at.get(symbol),
#             }

#     def latest_symbols(self) -> Dict[str, float]:
#         with self._lock:
#             return dict(self.updated_at)

import time
from typing import Dict, Optional


class TickSnapshot:
    def __init__(self):
        self.ltp: Optional[float] = None
        self.bid: Optional[float] = None
        self.ask: Optional[float] = None
        self.updated: Optional[float] = None

    def update(self, ltp=None, bid=None, ask=None):
        if ltp is not None:
            self.ltp = ltp
        if bid is not None:
            self.bid = bid
        if ask is not None:
            self.ask = ask
        self.updated = time.time()


class TickStore:
    def __init__(self):
        self.store: Dict[str, TickSnapshot] = {}

    def update_from_trade_tick(self, tick):
        """
        tick is truedata tick_feed object
        """
        symbol = getattr(tick, "symbol", None)
        ltp = getattr(tick, "ltp", None)

        if not symbol:
            return

        snap = self.store.setdefault(symbol, TickSnapshot())
        snap.update(ltp=ltp)

    def update_from_bidask_tick(self, tick):
        symbol = getattr(tick, "symbol", None)
        bid = getattr(tick, "bid", None)
        ask = getattr(tick, "ask", None)

        if not symbol:
            return

        snap = self.store.setdefault(symbol, TickSnapshot())
        snap.update(bid=bid, ask=ask)

    def pretty_print(self):
        print("-" * 60)
        for sym, snap in self.store.items():
            print(
                f"{sym:<15} "
                f"LTP={snap.ltp} "
                f"BID={snap.bid} "
                f"ASK={snap.ask} "
                f"updated={snap.updated}"
            )