from datetime import datetime
import locale

# 1. Data barang = list of list. Isi: [Kode, Nama Barang, Qty, Harga]
barang = [
    ["A2B", "SRG TGN N KK RIB WRN", 2, 9500],
    ["E11", "KK BB ISI 3 UK 0-3 BSK1", 1, 46900],
    ["A2E", "SGLT PLS WRN UK L", 1, 13500],
    ["L074A", "SGLT WRN PLS UK L SG10", 1, 11500],
    ["K047", "KERTAS KADO ANAK KCL UK 50X64 (1X50)", 1, 2000]
]

# 2. Header nota
sekarang = datetime.now()
nama_hari = sekarang.strftime("%A")
locale.setlocale(locale.LC_TIME, "id_ID.UTF-8")
tanggal = sekarang.strftime("%d %B %Y")
jam = sekarang.strftime("%H:%M:%S")
print(" " * 2 + "RIFATH BABY STORE BINTARO")
print(" " * 6 + "JL BINTARO UTAMA")
print(" " * 10 + "BINTARO")
print(f"No Trans : 1502-15789-23456 madun")
print(f"{nama_hari}, {tanggal} {jam}")
print("=" * 35)

# 3. Isi barang + hitung total
total_qty = 0
total_belanja = 0
no = 1

for kode, nama, qty, harga in barang:
    subtotal = qty * harga
    total_qty += qty
    total_belanja += subtotal

    print(f"{no}# {kode} {nama}")
    print(f"  {qty} PCS X {harga:,} {subtotal:,}")
    no += 1

print("=" * 35)
print(f"Total Qty       : {total_qty}")
print(f"Total Belanja   Rp.  {total_belanja:,}")
print(f"Nilai Hemat     Rp. 0")
print(f"Diskon Item     Rp. 0")
print("-" * 20 + "(-)")
print(f"Sub Total   Rp.  {total_belanja:,}")
print("\nPEMBAYARAN")
print("-" * 20)
print("Kartu : ")
print("1112333445******67")
print(f"QRIS     Rp. {total_belanja:,}")
print("\nTERIMAKASIH TELAH BERBELANJA DI")
print("=== RIFATH BABY STORE ===")
print("KAMI TUNGGU KEDATANGAN ANDA KEMBALI")
