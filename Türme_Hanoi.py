
def hanoi(n, start_stab, ziel_stab, hilfs_stab):

    if n == 1:
        print(f"Lege Scheibe 1 von Stab {start_stab} auf Stab {ziel_stab}")
        return

    hanoi(n - 1, start_stab, hilfs_stab, ziel_stab)

    print(f"Lege Scheibe {n} von Stab {start_stab} auf Stab {ziel_stab}")

    hanoi(n - 1, hilfs_stab, ziel_stab, start_stab)

anzahl_scheiben = int(input("Wie viele Scheiben?"))
print(f"Lösung für {anzahl_scheiben} Scheiben bei den Türmen von Hanoi:\n")

hanoi(anzahl_scheiben, "A", "C", "B")



