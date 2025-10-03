class morse:
    def __init__(self, s = 'di dit dah'):
        self.ans = []
        self.fend = True
        l = []
        self.rmin = ''
        self.rmax = ' '
        self.end = ''
        if ' ' in s:
            self.end = '.'
            self.rmin = ' '
            self.rmax = ', '
            l = s.split()
        else:
            l = s
        if s[-1] == ' ':
            self.end = ' '
        match len(l):
            case 2:
                self.p = l[0]
                self.pend = self.p
                self.t = l[1]
            case 3:
                self.p = l[0]
                self.pend = l[1]
                self.t = l[2]
            case 4:
                self.p = l[0]
                self.pend = l[1]
                self.end = l[3]
                self.t = l[2]

    def __pos__(self):
        self.ans.append(self.pend if self.fend else self.p)
        self.ans.append(self.rmin)
        self.fend = False
        return self
    
    def __neg__(self):
        self.ans.append(self.t)
        self.ans.append(self.rmin)
        self.fend = False
        return self
    
    def __invert__(self):
        self.ans[-1] = self.rmax
        self.fend = True
        return self
    
    def __str__(self):
        res = ''
        for i in self.ans[-2::-1]:
            res += i
        res += self.end
        return res