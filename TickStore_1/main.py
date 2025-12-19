# from truedata import TD_live
# import time
# import logging

# from tick_store import TickStore

# username = "Trial126"
# password = "venu126"
# port = 8086
# url = "push.truedata.in"

# symbols = ["NIFTY 50", "NIFTY BANK", "RELIANCE", "MARUTI"]

# store = TickStore()

# td_obj = TD_live(username, password, live_port=port, log_level=logging.WARNING, url=url)
# req_ids = td_obj.start_live_data(symbols)
# time.sleep(1)

# @td_obj.trade_callback
# def on_trade(tick_data):
#     # tick_data is usually dict-like. Ensure symbol key exists in your output.
#     sym = tick_data.get("symbol") or tick_data.get("Symbol") or tick_data.get("sym")
#     if sym:
#         store.update_trade(sym, tick_data)

# @td_obj.bidask_callback
# def on_bidask(bidask_data):
#     sym = bidask_data.get("symbol") or bidask_data.get("Symbol") or bidask_data.get("sym")
#     if sym:
#         store.update_bidask(sym, bidask_data)

# @td_obj.greek_callback
# def on_greeks(greek_data):
#     sym = greek_data.get("symbol") or greek_data.get("Symbol") or greek_data.get("sym")
#     if sym:
#         store.update_greeks(sym, greek_data)

# # CLI monitor loop (prints a clean summary every 1s)
# while True:
#     for s in symbols:
#         snap = store.snapshot(s)
#         tr = snap["trade"] or {}
#         ba = snap["bidask"] or {}
#         upd = snap["updated_at"]
#         ltp = tr.get("ltp") or tr.get("LTP") or tr.get("price")

#         bid = ba.get("bid") or ba.get("best_bid")
#         ask = ba.get("ask") or ba.get("best_ask")

#         print(f"{s:12}  LTP={ltp}  BID={bid}  ASK={ask}  updated={upd}")
#     print("-" * 80)
#     time.sleep(1)

from truedata import TD_live
import time
import logging

from tick_store import TickStore

# ---------------- CONFIG ----------------
username = "Trial126"
password = "venu126"
port = 8086
url = "push.truedata.in"

symbols = ["NIFTY 50", "NIFTY BANK", "RELIANCE", "MARUTI"]

# ---------------- INIT ----------------
store = TickStore()

td_obj = TD_live(
    username,
    password,
    live_port=port,
    log_level=logging.WARNING,
    url=url,
)

    

req_ids = td_obj.start_live_data(symbols)
time.sleep(1)

# ---------------- CALLBACKS ----------------

@td_obj.trade_callback
def on_trade(tick):
    """
    tick is a truedata tick_feed object
    """
    store.update_from_trade_tick(tick)


@td_obj.bidask_callback
def on_bidask(tick):
    store.update_from_bidask_tick(tick)


# (Optional: Greeks callback if you add it later)
# @td_obj.greek_callback
# def on_greeks(tick):
#     pass

# ---------------- MONITOR LOOP ----------------
while True:
    store.pretty_print()
    time.sleep(1)
