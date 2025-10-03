class ExceptionTree():
    def __init__(self):
        self.d = {0: type(f"Exception-{0}", (Exception,), {"n": 0})}
        self.d = {1: type(f"Exception-{1}", (Exception,), {"n": 1})}
    
    def __call__(self, n):
        if n not in self.d:
            self.d[n] = type(f"Exception-{n}", (self(n // 2),), {"n": n})
        exception = self.d[n]
        return exception