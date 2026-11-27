"""Contiguous memory allocation using First Fit and Best Fit."""
def allocate(blocks, requests, strategy="first_fit"):
    if strategy not in ("first_fit", "best_fit"):
        raise ValueError("Strategy must be first_fit or best_fit.")
    if any(not isinstance(x, int) or x <= 0 for x in blocks + requests):
        raise ValueError("Memory blocks and requests must be positive integers.")
    free = list(blocks)
    results = []
    for idx, size in enumerate(requests, 1):
        candidates = [i for i, available in enumerate(free) if available >= size]
        chosen = None
        if candidates:
            if strategy == "first_fit":
                chosen = candidates[0]
            else:
                chosen = min(candidates, key=lambda i: free[i])
            leftover = free[chosen] - size
            free[chosen] = leftover
        results.append({"request": f"R{idx}", "size": size,
                        "allocated_block": chosen + 1 if chosen is not None else None,
                        "status": "ALLOCATED" if chosen is not None else "NOT ALLOCATED"})
    return {"strategy": strategy, "allocations": results,
            "remaining_blocks": free,
            "total_free": sum(free),
            "external_fragmentation_indicator": len([x for x in free if x > 0]) > 1}
