from hitung_dasar import tambah, kurang
from hitung_lanjut import kali, bagi

def main():
    print("=== KALKULATOR SEDERHANA KELOMPOK ===")
    print("1. Penjumlahan (+)")
    print("2. Pengurangan (-)")
    print("3. Perkalian (*)")
    print("4. Pembagian (/)")

    pilihan = input("\nPilih menu (1/2/3/4): ")

    if pilihan in ["1", "2", "3", "4"]:
        try:
            angka1 = float(input("Masukkan angka pertama: "))
            angka2 = float(input("Masukkan angka kedua: "))

            if pilihan == "1":
                print(f"Hasil: {angka1} + {angka2} = {tambah(angka1, angka2)}")
            elif pilihan == "2":
                print(f"Hasil: {angka1} - {angka2} = {kurang(angka1, angka2)}")
            elif pilihan == "3":
                print(f"Hasil: {angka1} * {angka2} = {kali(angka1, angka2)}")
            elif pilihan == "4":
                print(f"Hasil: {angka1} / {angka2} = {bagi(angka1, angka2)}")
        except ValueError:
            print("Error: Harap masukkan angka yang valid!")
    else:
        print("Pilihan menu tidak tersedia.")

if __name__ == "__main__":
    main()