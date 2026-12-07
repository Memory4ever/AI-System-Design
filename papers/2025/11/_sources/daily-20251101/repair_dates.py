"""Recompute only the contract's conditional arXiv announcement bounds."""
import datetime as dt
import json
from zoneinfo import ZoneInfo
from repair_inspect import records

NY = ZoneInfo("America/New_York")
BJT = ZoneInfo("Asia/Shanghai")


def earliest(submitted):
    submitted = dt.datetime.fromisoformat(submitted.replace("Z", "+00:00")).astimezone(NY)
    for offset in range(8):
        day = submitted.date() + dt.timedelta(days=offset)
        cutoff = dt.datetime.combine(day, dt.time(14), NY)
        if day.weekday() > 4 or submitted > cutoff:
            continue
        if day.weekday() == 4:
            day += dt.timedelta(days=2)
        return dt.datetime.combine(day, dt.time(20), NY).astimezone(BJT)
    raise ValueError(submitted)


if __name__ == "__main__":
    for key, record in sorted(records().items()):
        attributes = record["attributes"]
        submitted = [x["date"] for x in attributes.get("dates", [])
                     if x.get("dateType") == "Submitted" and x.get("dateInformation") == "v1"]
        client = record["relationships"]["client"]["data"]["id"]
        if len(submitted) != 1 or client != "arxiv.content" or attributes.get("state") != "findable":
            print(key, "INVALID_IDENTITY_OR_VERSION")
            continue
        lower = earliest(submitted[0])
        upper = dt.datetime.fromisoformat(attributes["registered"].replace("Z", "+00:00")).astimezone(BJT)
        valid = lower <= upper and lower.date() == upper.date() == dt.date(2025, 10, 31)
        print(key, "BOUNDED" if valid else "CROSS_DAY_OR_CONFLICT", submitted[0], lower.isoformat(), upper.isoformat())
