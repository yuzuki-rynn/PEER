
def konversi_huruf(huruf):
    huruf = huruf.upper()
    if huruf == "A":
        return 4.0
    elif huruf == "B+":
        return 3.5
    elif huruf == "B":
        return 3.0
    elif huruf == "C+":
        return 2.5
    elif huruf == "C":
        return 2.0
    elif huruf == "D":
        return 1.0
    elif huruf == "E":
        return 0.0
    else:
        return None


def hitung_ipk(jumlah_mk):
    total_sks = 0
    total_nilai = 0

    for i in range(1, jumlah_mk + 1):
        sks = int(input(f"Mata kuliah {i}, masukkan jumlah SKS: "))
        huruf = input(f"Mata kuliah {i}, masukkan huruf mutu (A, B+, B, C+, C, D, E): ")
        bobot = konversi_huruf(huruf)

        if bobot is None:
            print("Huruf mutu tidak valid, coba lagi!")
            return

        total_sks += sks
        total_nilai += bobot * sks

    ipk = total_nilai / total_sks
    print(f"\nIPK Anda: {ipk:.2f}")

print("=== Program Perhitungan IPK (Huruf Mutu) ===")
jumlah_mk = int(input("Masukkan jumlah mata kuliah: "))
hitung_ipk(jumlah_mk)