def simulate_disk_scheduling(queue, head, maximum, algorithm, direction):
    requests = queue.copy()
    order = []
    movement_path = [head]
    current = head

    if algorithm == "FCFS":
        order = requests
    elif algorithm == "SSTF":
        pending = requests.copy()
        while pending:
            chosen = min(pending, key=lambda x: abs(x - current))
            order.append(chosen)
            pending.remove(chosen)
            current = chosen
    elif algorithm == "SCAN":
        left = sorted([x for x in requests if x < head])
        right = sorted([x for x in requests if x >= head])
        if direction == "right":
            order = right + ([maximum] if (not right or right[-1] != maximum) else []) + left[::-1]
        else:
            order = left[::-1] + ([0] if (not left or left[0] != 0) else []) + right
    else:  # C-SCAN
        left = sorted([x for x in requests if x < head])
        right = sorted([x for x in requests if x >= head])
        if direction == "right":
            order = right + ([maximum] if (not right or right[-1] != maximum) else []) + [0] + left
        else:
            order = left[::-1] + ([0] if (not left or left[0] != 0) else []) + [maximum] + right[::-1]

    total = 0
    current = head
    for position in order:
        total += abs(position - current)
        movement_path.append(position)
        current = position

    return {
        "algorithm": algorithm,
        "direction": direction,
        "order": order,
        "movement_path": movement_path,
        "total_head_movement": total,
        "average_movement": round(total / len(order), 2) if order else 0
    }
