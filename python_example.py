def stable_by_score(records):
    return sorted(records, key=lambda row: row["score"])
