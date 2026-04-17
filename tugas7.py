while True:
    print("\n===== MENU PROGRAM =====")
    print("1. Tampilkan Deret Fibonacci")
    print("2. Tampilkan Fibonacci sampai batas nilai")
    print("0. Keluar")

    pilih = input("Pilih menu: ")
    if pilih == "1":
        n = int(input("Masukkan jumlah deret: "))
        
        a, b = 0, 1
        print("Deret Fibonacci:")

        for i in range(n):
            print(a, end=" ")
            a, b = b, a + b
    elif pilih == "2":
        batas = int(input("Masukkan batas maksimum: "))
        
        a, b = 0, 1
        print("Fibonacci sampai batas:")

        while a <= batas:
            print(a, end=" ")
            a, b = b, a + b
    elif pilih == "0":
        print("Terima kasih, program selesai.")
        break
    else:
        print("Menu tidak tersedia!")