class newObject():
    def __str__(self):
        return ", ".join(f"{i}={self.__getattribute__(i)}" for i in dir(self)
              if not (callable(self.__getattribute__(i)) or '__' in i))

def mix(*args):
    new = newObject()
    for i in args:
        for j in dir(i):
            if not ('__' in j or callable(object.__getattribute__(i, j))):
                new.__setattr__(j,  object.__getattribute__(i, j))
    return new