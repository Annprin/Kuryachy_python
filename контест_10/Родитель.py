class Sire:
    def __init__(self):
        self._parent = self.__class__.mro()[1].__name__
    @property
    def parent(self):
        return self._parent
    

# class C(Sire):
#         pass

# class B(C):
#         pass

# print(C().parent, B().parent)