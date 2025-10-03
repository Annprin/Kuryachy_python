class vector:
    def __init__(self, vec):
        self.vec = list(vec)
    def __add__(self, other):
        new_vec = []
        for i, val in enumerate(other):
            new_vec.append(self.vec[i] + val)
        return vector(new_vec)
    __radd__ = __add__
    def __matmul__(self, other):
        mul = 0
        for i, val in enumerate(other):
            mul += self.vec[i] * val
        return mul
    def __str__(self):
        return ':'.join(str(val) for val in self.vec)
    def __iter__(self):
        return iter(self.vec)