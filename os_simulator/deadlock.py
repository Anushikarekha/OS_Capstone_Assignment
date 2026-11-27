"""Banker's safety algorithm."""
def bankers_safety(available, allocation, maximum):
    n = len(allocation)
    if n == 0 or len(maximum) != n:
        raise ValueError("Allocation and maximum matrices must have equal non-zero rows.")
    m = len(available)
    if any(len(row) != m for row in allocation + maximum):
        raise ValueError("All resource rows must match available-resource length.")
    if any(x < 0 for x in available):
        raise ValueError("Available resources cannot be negative.")
    need = []
    for i in range(n):
        row = []
        for j in range(m):
            if allocation[i][j] < 0 or maximum[i][j] < allocation[i][j]:
                raise ValueError("Invalid allocation/maximum values.")
            row.append(maximum[i][j] - allocation[i][j])
        need.append(row)
    work = available[:]
    finish = [False] * n
    sequence = []
    changed = True
    while changed:
        changed = False
        for i in range(n):
            if not finish[i] and all(need[i][j] <= work[j] for j in range(m)):
                work = [work[j] + allocation[i][j] for j in range(m)]
                finish[i] = True
                sequence.append(f"P{i}")
                changed = True
    return {"safe": all(finish), "safe_sequence": sequence if all(finish) else [],
            "need": need, "unfinished_processes": [f"P{i}" for i, done in enumerate(finish) if not done]}
