class NegExt:
    def __neg__(self):
        parent = self.__class__.mro()[2]
        try:
            return self.__class__(parent.__neg__(self))
        except AttributeError:
            try:
                return self.__class__(self[1:-1])
            except Exception:
                return self.__class__(self)