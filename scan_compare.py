"""
MEMBER 3: SCAN (Elevator) and comparison
Uses the same result format as fcfs_sstf.py.
SCAN rule: move in the chosen direction, go all the way to the disk
boundary, then reverse and serve the remaining requests.
"""

from fcfs_sstf import build_result


def scan(head, queue, disk_min, disk_max, direction):
    """SCAN / Elevator algorithm."""
    lower = sorted(c for c in queue if c < head)                # below head
    upper = sorted(c for c in queue if c >= head)               # at or above head

    path = []
    if direction == "up":
        sequence = upper + sorted(lower, reverse=True)
        path += upper
        if not path or path[-1] != disk_max:
            path.append(disk_max)          # reach the boundary before reversing
        path += sorted(lower, reverse=True)
    else:  # down
        down_part = sorted((c for c in queue if c <= head), reverse=True)
        up_part = sorted(c for c in queue if c > head)
        sequence = down_part + up_part
        path += down_part
        if not path or path[-1] != disk_min:
            path.append(disk_min)
        path += up_part

    return build_result("SCAN (" + direction + ")", head, sequence, path)


def compare(results):
    """
    Takes a list of result dictionaries.
    Returns a dict: totals (name -> total), best (name of lowest), best_total.
    """
    totals = {r["algorithm"]: r["total"] for r in results}
    best = min(totals, key=totals.get)
    return {"totals": totals, "best": best, "best_total": totals[best]}
