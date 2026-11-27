"""Disk head scheduling algorithms."""
def schedule(requests, head, algorithm="fcfs"):
    if not requests or any(not isinstance(x, int) or x < 0 for x in requests):
        raise ValueError("Provide a non-empty list of non-negative cylinder numbers.")
    if not isinstance(head, int) or head < 0:
        raise ValueError("Initial head position must be a non-negative integer.")
    if algorithm not in ("fcfs", "sstf"):
        raise ValueError("Algorithm must be fcfs or sstf.")
    pending = requests[:]
    order = []
    current = head
    while pending:
        if algorithm == "fcfs":
            nxt = pending.pop(0)
        else:
            nxt = min(pending, key=lambda x: (abs(x-current), x))
            pending.remove(nxt)
        order.append(nxt)
        current = nxt
    movement = sum(abs(order[i] - (head if i == 0 else order[i-1])) for i in range(len(order)))
    return {"algorithm": algorithm.upper(), "initial_head": head,
            "service_order": order, "total_head_movement": movement,
            "average_seek": round(movement/len(order), 2)}
