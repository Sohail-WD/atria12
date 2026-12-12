CANDIDATE = {"f1": 0.86, "latency_ms": 180.0}
PROD = {"f1": 0.83, "latency_ms": 150.0}

SCORE_ROWS = [
    {"id": 1, "score": 0.91},
    {"id": 2, "score": 0.40},
    {"id": 3, "score": 0.70},
    {"id": 4, "score": 0.69},
]

def should_promote(candidate, prod, metric, min_delta):
    if metric not in candidate or metric not in prod:
        return False

    return candidate[metric] >= prod[metric] + min_delta


def passes_gates(candidate, gates):
    for metric, (op, value) in gates.items():
        if metric not in candidate:
            return False

        if op == "min" and candidate[metric] < value:
            return False

        if op == "max" and candidate[metric] > value:
            return False

    return True


def batch_predict(rows, threshold):
    return sorted(
        row["id"] for row in rows
        if row["score"] >= threshold
    )
