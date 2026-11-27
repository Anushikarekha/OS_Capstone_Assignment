"""CPU scheduling algorithms and performance metrics."""
from collections import deque

def _validate(processes):
    if not processes:
        raise ValueError("At least one process is required.")
    seen = set()
    for p in processes:
        if not isinstance(p.get("pid"), str) or not p["pid"].strip():
            raise ValueError("Each process needs a non-empty string pid.")
        if p["pid"] in seen:
            raise ValueError(f"Duplicate process id: {p['pid']}")
        seen.add(p["pid"])
        for key in ("arrival", "burst"):
            if not isinstance(p.get(key), int) or p[key] < 0:
                raise ValueError(f"{key} for {p['pid']} must be a non-negative integer.")
        if p["burst"] == 0:
            raise ValueError("Burst time must be greater than zero.")

def _metrics(processes, completion, gantt):
    rows = []
    for p in processes:
        pid = p["pid"]
        tat = completion[pid] - p["arrival"]
        waiting = tat - p["burst"]
        rows.append({"pid": pid, "arrival": p["arrival"], "burst": p["burst"],
                     "completion": completion[pid], "turnaround": tat, "waiting": waiting})
    n = len(rows)
    return {"processes": rows,
            "average_waiting": round(sum(x["waiting"] for x in rows)/n, 2),
            "average_turnaround": round(sum(x["turnaround"] for x in rows)/n, 2),
            "gantt": gantt}

def fcfs(processes):
    _validate(processes)
    time, completion, gantt = 0, {}, []
    for p in sorted(processes, key=lambda x: (x["arrival"], x["pid"])):
        start = max(time, p["arrival"])
        if start > time: gantt.append({"pid": "IDLE", "start": time, "end": start})
        end = start + p["burst"]
        gantt.append({"pid": p["pid"], "start": start, "end": end})
        completion[p["pid"]] = end
        time = end
    return _metrics(processes, completion, gantt)

def sjf_non_preemptive(processes):
    _validate(processes)
    remaining = {p["pid"]: p.copy() for p in processes}
    time, completion, gantt = 0, {}, []
    while remaining:
        ready = [p for p in remaining.values() if p["arrival"] <= time]
        if not ready:
            nxt = min(p["arrival"] for p in remaining.values())
            gantt.append({"pid": "IDLE", "start": time, "end": nxt})
            time = nxt
            continue
        p = min(ready, key=lambda x: (x["burst"], x["arrival"], x["pid"]))
        end = time + p["burst"]
        gantt.append({"pid": p["pid"], "start": time, "end": end})
        completion[p["pid"]] = end
        time = end
        del remaining[p["pid"]]
    return _metrics(processes, completion, gantt)

def round_robin(processes, quantum):
    _validate(processes)
    if not isinstance(quantum, int) or quantum <= 0:
        raise ValueError("Round Robin quantum must be a positive integer.")
    arrivals = sorted(processes, key=lambda x: (x["arrival"], x["pid"]))
    rem = {p["pid"]: p["burst"] for p in processes}
    completion, gantt = {}, []
    q, i, time = deque(), 0, 0
    while i < len(arrivals) or q:
        if not q and i < len(arrivals) and time < arrivals[i]["arrival"]:
            gantt.append({"pid": "IDLE", "start": time, "end": arrivals[i]["arrival"]})
            time = arrivals[i]["arrival"]
        while i < len(arrivals) and arrivals[i]["arrival"] <= time:
            q.append(arrivals[i]["pid"]); i += 1
        if not q: continue
        pid = q.popleft()
        run = min(quantum, rem[pid])
        start, time = time, time + run
        gantt.append({"pid": pid, "start": start, "end": time})
        rem[pid] -= run
        while i < len(arrivals) and arrivals[i]["arrival"] <= time:
            q.append(arrivals[i]["pid"]); i += 1
        if rem[pid] > 0: q.append(pid)
        else: completion[pid] = time
    return _metrics(processes, completion, gantt)
