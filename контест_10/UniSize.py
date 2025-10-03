class Dsc:
    def __get__(self, obj, cls):
        try:
            obj.size = len(obj)
        except Exception:
            try:
                obj.size = abs(obj)
            except Exception:
                obj.size = 0
        return obj.size

def sizer(cls):
    cls.size = Dsc()
    return cls