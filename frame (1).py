kecepatan = 0
bahan_bakar = 50

while True:
    print("\n=== MENU KENDARAAN ===")
    print("1. Tambah kecepatan")
    print("2. Kurangi kecepatan")
    print("3. Lihat status")
    print("4. Keluar")

    pilihan = input("Pilih menu: ")

    if pilihan == "1":
        if kecepatan < 120:
            kecepatan += 10
            if kecepatan > 120:
                kecepatan = 120
            print("Kecepatan sekarang:", kecepatan, "km/jam")
        else:
            print("Kecepatan sudah maksimal!")

    elif pilihan == "2":
        if kecepatan > 0:
            kecepatan -= 10
            if kecepatan < 0:
                kecepatan = 0
            print("Kecepatan sekarang:", kecepatan, "km/jam")
        else:
            print("Kendaraan sudah berhenti!")

    elif pilihan == "3":
        print("Status kendaraan:")
        print("Kecepatan:", kecepatan, "km/jam")
        print("Sisa bahan bakar:", bahan_bakar, "liter")

    elif pilihan == "4":
        print("Keluar dari program.")
        break

    else:
        print("Pilihan tidak valid!")

    # konsumsi bahan bakar jika kendaraan berjalan
    if kecepatan > 0:
        bahan_bakar -= 5

    if bahan_bakar <= 0:
        print("Bahan bakar habis, kendaraan berhenti.")
        break