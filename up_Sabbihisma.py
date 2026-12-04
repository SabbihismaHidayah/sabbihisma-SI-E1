ulang = "y"
while ulang == "y":
    # judul
    print("====Parkir Kampus====")
    # input
    jenis = input("Masukkan Jenis Kendaraan (Sepeda Motor / Mobil / Bus) :")
    lama = int(input("Masukkan Lama Parkir (jam) :"))
    # percabangan tarif
    if jenis.lower() == "sepeda motor" or jenis.lower() == "motor":
        tarif = 2000
    elif jenis.lower() == "mobil":
        tarif = 5000
    elif jenis.lower() == "bus":
        tarif = 10000
    else:
        tarif = 0
    # rumus sebelum biaya tambahan
    biaya = tarif * lama
    # percabangan biaya tambahan
    if lama > 5:
        tambahan = 5000
    else:
        tambahan = 0
    # rumus sesudah biaya tambahan
    totalakhir = biaya + tambahan
    # output
    print("\nJenis Kendaraan :", jenis)
    print("Lama Parkir :", lama, "jam")
    print("Tarif Per Jam :", tarif)
    print("Biaya Parkir :", biaya)
    print("Biaya Tambahan :", tambahan)
    print("Total Pembayaran :", totalakhir)
    # while perulangan
    ulang = input("\nIngin Transaksi Lagi? (y/n) :").lower()
