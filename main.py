# 6-mashq
def raqamlar_yigindi(n):
    return sum(int(x) for x in str(abs(n)))
# 7-mashq
def teskari(royxat):
    return royxat[::-1]
# 8-mashq
def palindrom_gap(matn):
    toza = "".join(x.lower() for x in matn if x.isalnum())
    return toza == toza[::-1]
# 9-mashq
def n_tub(n):
    natija = []
    son = 2
    while len(natija) < n:
        if tubmi(son):
            natija.append(son)
        son += 1
    return natija
# 10-mashq
def tozalab_sortla(royxat):
    return sorted(set(royxat))
