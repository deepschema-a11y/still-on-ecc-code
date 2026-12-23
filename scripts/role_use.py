"""role_use.py - roles assigned to users who never used any of their transactions.

assign.csv: user,role      roles.csv: role,tcode      use.csv: user,tcode
"""
def unused_assignments(assign, roles, use):
    used = {(u["user"], u["tcode"]) for u in use}
    tcodes = {}
    for r in roles:
        tcodes.setdefault(r["role"], set()).add(r["tcode"])
    return [(a["user"], a["role"]) for a in assign
            if tcodes.get(a["role"])
            and not any((a["user"], t) in used for t in tcodes[a["role"]])]
