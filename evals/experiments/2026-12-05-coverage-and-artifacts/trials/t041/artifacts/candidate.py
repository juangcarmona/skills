def select_jobs(jobs, limit):
    if isinstance(limit, bool) or not isinstance(limit, int) or limit < 0:
        raise ValueError("limit must be a non-negative integer")

    if limit == 0:
        return []

    selected = []
    for job in jobs:
        if job["enabled"] is True:
            selected.append(job)
            if len(selected) == limit:
                break
    return selected
