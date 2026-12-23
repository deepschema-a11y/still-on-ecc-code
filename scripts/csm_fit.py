"""csm_fit.py - checks the conditions for leaving a system in reduced support."""
CONDITIONS = {
    "no_statutory_processing": "statutory processing depends on it",
    "not_internet_facing": "it is reachable from the internet",
    "users_under_limit": "too many users have access",
    "restore_tested": "restore has not been tested",
    "end_date_set": "it has no end date",
}

def objections(system):
    return [why for key, why in CONDITIONS.items() if not system.get(key)]
