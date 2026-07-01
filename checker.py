class Checker:
    def length_check(self, string1, string2):
        L1 = len(string1)
        L2 = len(string2)
        return (1 - abs(L1 - L2) / min(L1, L2)) * 60

    def alphabet_check(self, string1, string2):
        L1 = len(set(string1).intersection(set(string2)))
        L2 = len(set(string1).union(set(string2)))
        return (L1 / L2) * 40