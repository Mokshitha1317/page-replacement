def simulate_page_replacement(pages, capacity, algorithm):
    frames = []
    history = []
    faults = hits = 0
    last_used = {}
    for i, page in enumerate(pages):
        hit = page in frames
        if hit:
            hits += 1
        else:
            faults += 1
            if len(frames) < capacity:
                frames.append(page)
            elif algorithm == "FIFO":
                frames.pop(0)
                frames.append(page)
            elif algorithm == "LRU":
                victim = min(frames, key=lambda p: last_used.get(p, -1))
                frames[frames.index(victim)] = page
            else:  # OPTIMAL
                future = pages[i + 1:]
                def next_use(p):
                    return future.index(p) if p in future else float("inf")
                victim = max(frames, key=next_use)
                frames[frames.index(victim)] = page
        last_used[page] = i
        history.append({
            "step": i + 1,
            "page": page,
            "frames": frames.copy(),
            "status": "Hit" if hit else "Fault"
        })
    return {
        "algorithm": algorithm,
        "history": history,
        "page_faults": faults,
        "page_hits": hits,
        "hit_ratio": round(hits / len(pages) * 100, 2),
        "fault_ratio": round(faults / len(pages) * 100, 2)
    }
