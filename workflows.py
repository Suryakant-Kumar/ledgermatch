def net(events):
    total = 0
    seen = set()
    for key,amount in events:
        if key not in seen:
            seen.add(key)
            total += amount
    return total

def state(capture, refund):
    return "refunded" if refund else "captured"

def match(ref, expected, rows):
    return "matched" if (ref,expected) in map(tuple,rows) else "missing"
