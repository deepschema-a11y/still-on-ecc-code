"""providers.py - weighted score for support proposals."""
WEIGHTS = {"coverage": 3, "legal": 3, "security": 3, "response": 2,
           "references": 2, "exit": 1, "price": 2}

def score(answers):
    """answers: {criterion: 0..5}; anything unanswered scores zero."""
    return round(100 * sum(WEIGHTS[k] * answers.get(k, 0) for k in WEIGHTS)
                 / (5 * sum(WEIGHTS.values())))

def must_haves(answers, floor=3, keys=("coverage", "legal", "security")):
    return [k for k in keys if answers.get(k, 0) < floor]
