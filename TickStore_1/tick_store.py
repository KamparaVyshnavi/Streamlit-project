from dataclasses import dataclass, field
from threading import RLock
from typing import Any, Dict
import time


@dataclass
class TickStore:
    """
    Thread-safe in-memory store for latest tick data.
    Used by TickStore_1 for live feed and replay.
    """

    _lock: RLock = field(default_factory=RLock, init=False)

    trade: Dict[str, Dict[str, Any]] = field(default_factory=dict)
    bidask: Dict[str, Dict[str, Any]] = field(default_factory=dict)
    updated_at: Dict[str, float] = field(default_factory=dict)

    # ---------------- INTERNAL HELPERS ----------------

    def _touch(self, symbol: str) -> None:
        self.updated_at[symbol] = time.time()

    # ---------------- LIVE FEED UPDATE ----------------

    def update_from_trade_tick(self, tick) -> None:
        """
        Update store from a TrueData trade tick object.
        """
        with self._lock:
            symbol = getattr(tick, "symbol", None)
            if not symbol:
                return

            # Extract LTP safely
            ltp = (
                getattr(tick, "ltp", None)
                or getattr(tick, "LTP", None)
                or getattr(tick, "price", None)
                or getattr(tick, "last_price", None)
            )

            self.trade[symbol] = {
                "ltp": ltp,
                "raw": tick,
            }
            self._touch(symbol)

    # ---------------- CSV REPLAY UPDATE ----------------

    def update_from_trade_row(self, row: Dict[str, Any]) -> None:
        """
        Update store from a CSV row (dict).
        Expected columns: symbol, ltp (or LTP / price).
        """
        with self._lock:
            symbol = row.get("symbol") or row.get("Symbol")
            if not symbol:
                return

            ltp = (
                row.get("ltp")
                or row.get("LTP")
                or row.get("price")
                or row.get("last_price")
            )

            try:
                ltp = float(ltp) if ltp is not None else None
            except ValueError:
                ltp = None

            self.trade[symbol] = {
                "ltp": ltp,
                "raw": row,
            }
            self._touch(symbol)

    # ---------------- BID / ASK (OPTIONAL) ----------------

    def update_from_bidask_tick(self, tick) -> None:
        """
        Update bid/ask from TrueData tick.
        """
        with self._lock:
            symbol = getattr(tick, "symbol", None)
            if not symbol:
                return

            self.bidask[symbol] = tick
            self._touch(symbol)

    # ---------------- DISPLAY ----------------

    def pretty_print(self) -> None:
        """
        Print latest snapshot for all symbols.
        """
        with self._lock:
            if not self.trade:
                print("No data yet.")
                return

            for symbol, data in self.trade.items():
                ltp = data.get("ltp")
                age = time.time() - self.updated_at.get(symbol, 0)
                print(
                    f"{symbol:15} | LTP: {ltp!s:10} | Age: {age:5.1f}s"
                )

            print("-" * 50)
