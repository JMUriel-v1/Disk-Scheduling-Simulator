"""
MEMBER 2: FCFS and SSTF
Each function returns the shared result dictionary:
  algorithm, initial_head, sequence, path, movements, total
For FCFS/SSTF, 'path' is the same as 'sequence'.
These functions never print and never modify the original queue.
"""


def build_result(name, head, sequence, path):
    """Compute movements (absolute differences) and total for a path."""
    movements = []
    current = head
    for pos in path:
        movements.append(abs(pos - current))
        current = pos
    return {
        "algorithm": name,
        "initial_head": head,
        "sequence": list(sequence),
        "path": list(path),
        "movements": movements,
        "total": sum(movements),
    }


def fcfs(head, queue):
    """First Come First Served: serve requests in the order given."""
    sequence = list(queue)  # copy
    return build_result("FCFS", head, sequence, sequence)


def sstf(head, queue):
    """Shortest Seek Time First: always serve the closest pending request."""
    pending = list(queue)  # copy so the original is untouched
    sequence = []
    current = head
    while pending:
        # Tie rule: if two requests are equally close, pick the lower cylinder.
        closest = min(pending, key=lambda c: (abs(c - current), c))
        pending.remove(closest)
        sequence.append(closest)
        current = closest
    return build_result("SSTF", head, sequence, sequence)
