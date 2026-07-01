class Checker:
    def length_check(self, param, param1):
        L1 = len(param)
        L2 = len(param1)
        return (1 - abs(L1 - L2) / min(L1, L2)) * 60