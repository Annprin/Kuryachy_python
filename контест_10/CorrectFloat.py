from functools import wraps

class Fix():
    def __init__(self, n):
        self.n = n
    def __call__(self, fun):
        @wraps(fun)
        def decorator(*args, **kwargs):
            newargs = []
            for i in args:
                try:
                    newargs.append(round(i, self.n))
                except Exception:
                    newargs.append(i)
            args = newargs
            for key, i in kwargs.items():
                try:
                    kwargs[key] = round(i, self.n)
                except Exception:
                    pass
            try:
                return round(fun(*args, **kwargs), self.n)
            except Exception:
                return fun(*args, **kwargs)
        return decorator