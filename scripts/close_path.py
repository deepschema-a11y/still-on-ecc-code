"""close_path.py - earliest finish of a close, given task dependencies."""
def finish_times(tasks):
    """tasks: {name: (hours, [names it waits for])}. Assumes no cycles."""
    done = {}

    def end(name):
        if name not in done:
            hours, waits = tasks[name]
            done[name] = hours + max((end(w) for w in waits), default=0)
        return done[name]

    for name in tasks:
        end(name)
    return done

if __name__ == "__main__":
    demo = {"stock": (3, []), "billing": (2, []), "costing": (4, ["stock"]),
            "ledger": (2, ["costing", "billing"])}
    for name, hours in sorted(finish_times(demo).items(), key=lambda x: x[1]):
        print(f"{name:<10}{hours}")
