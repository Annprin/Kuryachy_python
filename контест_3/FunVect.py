def superposition(funmod, funseq):
    funres = []
    for i in funseq:
        def new_func(x, y = i):
            return(funmod(y(x)))
        funres.append(new_func)
    return funres