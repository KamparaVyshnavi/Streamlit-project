# replay_datahub.py

import csv

import time

from TickStore_1.type_norm import InstrumentProfile, NormalizedTick



class ReplayDataHub:

    def __init__(self, csv_path, speed=1.0):

        self.rows = list(csv.DictReader(open(csv_path)))

        self.speed = speed

        self.i = 0



    def get_next_tick(self, block=True):

        if self.i >= len(self.rows):

            time.sleep(0.5)

            return None



        r = self.rows[self.i]

        self.i += 1



        profile = InstrumentProfile(

            index_id=r["index_id"],

            instrument_type=r["instrument_type"], # type: ignore

            symbol=r["symbol"]

        )



        tick = NormalizedTick(

            ts=time.time(),

            profile=profile,

            ltp=float(r["ltp"]),

            bid=float(r["bid"]),

            ask=float(r["ask"])

        )



        if block:

            time.sleep(0.2 / self.speed)



        return tick



