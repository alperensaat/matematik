def faktoriyel(sayi):
    sonuc = 1
    for i in range (1,sayi+1):
        sonuc=sonuc*i
    return(sonuc)

def permutasyon(n,r):
    sonuc=faktoriyel(n)/faktoriyel(n-r)
    print(sonuc)