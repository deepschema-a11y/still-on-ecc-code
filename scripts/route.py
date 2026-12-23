"""route.py - a first indication only; the answers need judgment."""
def indicate(process_fit, data_quality, restructuring):
    """process_fit and data_quality 1-5; restructuring True if the company is changing shape."""
    if restructuring:
        return "look at selective transition"
    if process_fit >= 4 and data_quality >= 3:
        return "look at conversion"
    if process_fit <= 2:
        return "look at new implementation"
    return "assess further"
