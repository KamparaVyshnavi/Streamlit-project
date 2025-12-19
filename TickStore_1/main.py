import time
import argparse
import logging
import sys

from tick_store import TickStore


# ---------------- LIVE MODE ----------------
def run_live_mode(store):
    """
    Live TrueData mode.
    Only use if subscription is active.
    """
    from truedata import TD_live  # IMPORT ONLY INSIDE FUNCTION

    USERNAME = "Trial126"
    PASSWORD = "venu126"
    PORT = 8086
    URL = "push.truedata.in"
    SYMBOLS = ["NIFTY 50", "NIFTY BANK", "RELIANCE", "MARUTI"]

    try:
        td_obj = TD_live(
            USERNAME,
            PASSWORD,
            live_port=PORT,
            log_level=logging.WARNING,
            url=URL,
        )

        td_obj.start_live_data(SYMBOLS)
        time.sleep(1)

    except Exception as e:
        print("Failed to start live TrueData feed.")
        print("Reason:", str(e))
        sys.exit(1)

    @td_obj.trade_callback
    def on_trade(tick):
        store.update_from_trade_tick(tick)

    @td_obj.bidask_callback
    def on_bidask(tick):
        store.update_from_bidask_tick(tick)

    print("Live mode started successfully.")

    try:
        while True:
            store.pretty_print()
            time.sleep(1)
    except KeyboardInterrupt:
        print("Shutting down live mode cleanly.")


# ---------------- REPLAY MODE ----------------
def run_replay_mode(store, csv_path):
    """
    Offline CSV replay mode.
    """
    print(f"Running replay mode using CSV: {csv_path}")

    import csv

    try:
        with open(csv_path, newline="") as f:
            reader = csv.DictReader(f)
            for row in reader:
                store.update_from_trade_row(row)
                store.pretty_print()
                time.sleep(0.5)

    except FileNotFoundError:
        print(f"CSV file not found: {csv_path}")
        sys.exit(1)
    except KeyboardInterrupt:
        print("Replay interrupted by user.")


# ---------------- ENTRY POINT ----------------
def main():
    parser = argparse.ArgumentParser(description="TickStore_1 runner")
    parser.add_argument(
        "--mode",
        choices=["live", "replay"],
        default="replay",
        help="Execution mode",
    )
    parser.add_argument(
        "--csv",
        default="sample_ticks.csv",
        help="CSV file for replay mode",
    )

    args = parser.parse_args()

    store = TickStore()

    if args.mode == "live":
        print("Starting in LIVE mode.")
        run_live_mode(store)
    else:
        print("Starting in REPLAY mode.")
        run_replay_mode(store, args.csv)


if __name__ == "__main__":
    main()
