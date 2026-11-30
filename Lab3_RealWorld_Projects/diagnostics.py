process_log = []

def monitor(func):
    def wrapper(*args, **kwargs):
        process_log.append(f"START {func.__name__}")
        result = func(*args, **kwargs)
        process_log.append(f"END {func.__name__} -> processed {result['processed']} readings")
        return result
    return wrapper

to_volts = lambda raw: round(raw * 0.1, 1)
is_abnormal = lambda volts: volts > 15.0 or volts < 1.0

def validate(reading):
    try:
        number = int(reading)
    except (ValueError, TypeError):
        raise ValueError(f"non-numeric value: {reading}")
    if not 0 <= number <= 199:
        raise ValueError(f"out of range: {number}")
    return number

def trace_abnormal(volts, depth=1):
    if not is_abnormal(volts):           # base condition
        return depth
    step = -2.5 if volts > 15.0 else 2.5
    return trace_abnormal(round(volts + step, 1), depth + 1)

@monitor
def process_stream(stream):
    processed = valid = invalid = 0
    abnormal = []
    for reading in stream:
        processed += 1
        try:
            volts = to_volts(validate(reading))
        except ValueError:
            invalid += 1
            continue
        valid += 1
        if is_abnormal(volts):
            abnormal.append((volts, trace_abnormal(volts)))
    return {"processed": processed, "valid": valid,
            "invalid": invalid, "abnormal": abnormal}

def build_report(results):
    status = "NORMAL" if not results["abnormal"] else (
        "WARNING" if len(results["abnormal"]) < 5 else "CRITICAL")
    return {**results, "status": status}