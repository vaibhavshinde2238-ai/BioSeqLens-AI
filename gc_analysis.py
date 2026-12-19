def analyze_composition(sequence: str):
    sequence = sequence.upper()
    length = len(sequence)
    if length == 0:
        raise ValueError("Cannot analyze an empty sequence.")

    counts = {base: sequence.count(base) for base in "ATGC"}
    percentages = {
        base: (counts[base] / length) * 100
        for base in "ATGC"
    }
    gc_percent = ((counts["G"] + counts["C"]) / length) * 100

    return {
        "length": length,
        "counts": counts,
        "percentages": percentages,
        "gc_percent": gc_percent
    }
