def sheff(A, B):
    return not(A or B) if not(bool(A) ^ bool(B)) else A if A else B