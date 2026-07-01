class Checker:
    def length_check(self, string1, string2):
        L1 = len(string1)
        L2 = len(string2)
        return (1 - abs(L1 - L2) / min(L1, L2)) * 60

    def alphabet_check(self, param, param1):
        L1 = len(set(param).intersection(set(param1)))
        L2 = len(set(param).union(set(param1)))
        return (L1 / L2) * 40