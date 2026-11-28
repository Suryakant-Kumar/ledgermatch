def net(events):
    total = 0
    seen = set()
    for key,amount in events:
        if key not in seen:
            seen.add(key)
            total += amount
    return total

def state(capture, refund):
    if refund < 0 or capture-refund<0:
        return "invalid"
    elif refund == 0:
        return "captured"
    elif refund == capture:
        return "refunded"
    else:
        return "partial"

def match(ref, expected, rows):
    return "matched" if (ref,expected) in map(tuple,rows) else "missing"
