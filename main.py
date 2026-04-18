def olib_tashla(matn):
    unli_harflar = 'aeiouAEIOU'
    yangi_matn = ''
    for harf in matn:
        if harf not in unli_harflar:
            yangi_matn += harf
    return yangi_matn

matn = input("Matn kiriting: ")
print(olib_tashla(matn))