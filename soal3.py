try:
    f1 = input("Nama file 1: ")
    f2 = input("Nama file 2: ")

    with open(f1, "r") as a, open(f2, "r") as b:
        w1 = set(a.read().lower().split())
        w2 = set(b.read().lower().split())

    print("Kata yang muncul di kedua file:")
    print(w1 & w2)

except FileNotFoundError:
    print("Error: file tidak ditemukan atau tidak bisa dibaca")

    