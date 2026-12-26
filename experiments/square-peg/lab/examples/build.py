"""Regenerate rational polygon examples. The rounding defines the input polygons."""
import json
import math
from pathlib import Path


def arc(lo, hi, count, steps_per_turn):
    result = []
    for i in range(count+1):
        theta = math.tau*i/steps_per_turn
        r = lo + (hi-lo)*i/count
        result.append([round(r*math.cos(theta), 6), round(r*math.sin(theta), 6)])
    return result


def save(name, **data):
    target = Path(__file__).with_name(name + ".json")
    data.update(r=1, d=0.1, T=[[1.3, 0], [1.6, 0]])
    target.write_text(json.dumps(data, indent=2)+"\n")


if __name__ == "__main__":
    save("transverse", mode="transverse", P1=arc(1.06, 1.1, 48, 24),
         P2=arc(1.012, 1.04, 48, 24), Q=[[0, 0], [0, 0.4]])
    save("winding", mode="winding", P=arc(1.04, 1.09, 32, 16),
         Q=arc(0.25, 0.45, 12, 12))
