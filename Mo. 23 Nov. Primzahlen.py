def Primzahl(n):
    teiler = 2
    faktoren = []
    while teiler * teiler <= n:
        if n % teiler == 0:
            faktoren.append(teiler)
            while n % teiler == 0:
                n //= teiler

        teiler += 1
    if n > 1:
        faktoren.append(teiler)
    return faktoren

print(Primzahl(345634646))




