"""Generator tabel kebenaran dan pemeriksa kesetaraan proposisi."""


def truth_table():
    """Buat tabel P, Q, (P AND Q), (P OR Q), dan NOT P."""
    rows = []
    for p in (True, False):
        for q in (True, False):
            rows.append({
                "P": p, "Q": q, "P_AND_Q": p and q,
                "P_OR_Q": p or q, "NOT_P": not p
            })
    return rows


def equivalent(expression_a, expression_b, variables=("P", "Q")):
    """Periksa dua fungsi proposisi untuk seluruh kombinasi nilai."""
    import itertools
    for values in itertools.product((False, True), repeat=len(variables)):
        assignment = dict(zip(variables, values))
        if expression_a(**assignment) != expression_b(**assignment):
            return False
    return True


if __name__ == "__main__":
    print("P     Q     P AND Q   P OR Q   NOT P")
    for row in truth_table():
        print(*(str(row[key]) for key in
                ("P", "Q", "P_AND_Q", "P_OR_Q", "NOT_P")), sep="     ")
    print("De Morgan setara:",
          equivalent(lambda P, Q: not (P and Q),
                     lambda P, Q: (not P) or (not Q)))
