"""capacity.py - months until a resource reaches a limit at its recent rate."""
def months_left(samples, limit):
    """samples: monthly values, oldest first."""
    if len(samples) < 2:
        return None
    rate = (samples[-1] - samples[0]) / (len(samples) - 1)
    if rate <= 0:
        return None
    return max(0, round((limit - samples[-1]) / rate, 1))

if __name__ == "__main__":
    print("data volume:", months_left([3020, 3050, 3090, 3120], 3600))
    print("batch window hours:", months_left([5.1, 5.3, 5.4, 5.8], 7.0))
