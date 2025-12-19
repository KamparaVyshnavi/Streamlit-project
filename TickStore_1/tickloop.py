# tickloop.py

import time

from TickStore_1.tick_store import TickStore, TickSnapshot
from TickStore_1.replay_datahub import ReplayDataHub

def run_replay(csv_path: str, speed: float = 1.0):
    """
    Runs an offline replay loop:
    CSV -> ReplayDataHub -> TickStore
    """

    store = TickStore()
    hub = ReplayDataHub(csv_path, speed=speed)

    print("Starting offline replay...")

    while True:
        tick = hub.get_next_tick(block=True)

        if tick is None:
            print("Replay finished.")
            break

        symbol = tick.profile.symbol
        # snap = store.store.setdefault(symbol, store.store.get(symbol))
        snap = store.store.setdefault(symbol, TickSnapshot())

        # Update TickStore using normalized tick
        snap.update(
            ltp=tick.ltp,
            bid=tick.bid,
            ask=tick.ask,
        )

        # Optional: show progress
        store.pretty_print()

        # small sleep to keep console readable
        time.sleep(0.1)
if __name__ == "__main__":
    import sys

    if len(sys.argv) < 2:
        print("Usage: python -m TickStore_1.tickloop <csv_path>")
        sys.exit(1)

    csv_path = sys.argv[1]
    run_replay(csv_path)
   