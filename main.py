# WARKOP WALIKOTA - Kelompok 5
# Nadila : Modul 1 (Linked List Menu) + Modul 3A (Stack Undo)
# Rista  : Modul 2 (Queue Dapur) + Modul 3B (DLL Struk)
#          + Modul 4 (Quick Sort + File Laporan)
# Menu utama dikerjakan bersama.

class NadilaMenuNode:
    def __init__(self, kode, nama, kategori, harga, stok):
        self.kode = kode
        self.nama = nama
        self.kategori = kategori
        self.harga = harga
        self.stok = stok
        self.next = None
class NadilaMenuList:
    def __init__(self):
        self.head = None

    def nadila_tambah_menu(self, kode, nama, kategori, harga, stok):
        baru = NadilaMenuNode(kode, nama, kategori, harga, stok)
        if self.head is None:
            self.head = baru
            return
        bantu = self.head
        while bantu.next is not None:
            bantu = bantu.next
        bantu.next = baru

    def nadila_cari_menu(self, kode):
        bantu = self.head
        while bantu is not None:
            if bantu.kode == kode:
                return bantu
            bantu = bantu.next
        return None

    def nadila_tampilkan_katalog(self):
        print("\nKode | Nama | Kategori | Harga | Stok")
        bantu = self.head
        while bantu is not None:
            print(f"{bantu.kode} | {bantu.nama} | {bantu.kategori} | Rp{bantu.harga} | {bantu.stok}")
            bantu = bantu.next

    def nadila_reverse_list(self):
        sebelum = None
        sekarang = self.head
        while sekarang is not None:
            sesudah = sekarang.next   # simpan node berikutnya
            sekarang.next = sebelum   # balik arah pointer
            sebelum = sekarang
            sekarang = sesudah
        self.head = sebelum

