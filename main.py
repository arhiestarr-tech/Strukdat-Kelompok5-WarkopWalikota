# WARKOP WALIKOTA - Kelompok 5
# Nadila : Modul 1 (Linked List Menu) + Modul 3A (Stack Undo)
# Rista  : Modul 2 (Queue Dapur) + Modul 3B (DLL Struk)
#          + Modul 4 (Quick Sort + File Laporan)
# Menu utama dikerjakan bersama.

# MODUL 1: SINGLY LINKED LIST MENU (Nadila)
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

# MODUL 3A: STACK UNDO (Nadila)
class NadilaItemNode:
    def __init__(self, menu, jumlah):
        self.menu = menu
        self.jumlah = jumlah
        self.next = None


class NadilaStack:
    def __init__(self):
        self.top = None

    def nadila_push(self, menu, jumlah):
        baru = NadilaItemNode(menu, jumlah)
        baru.next = self.top
        self.top = baru

    def nadila_pop(self):
        if self.top is None:
            return None
        keluar = self.top
        self.top = keluar.next
        keluar.next = None
        return keluar

    def nadila_total_harga(self):
        total = 0
        bantu = self.top
        while bantu is not None:
            total += bantu.menu.harga * bantu.jumlah
            bantu = bantu.next
        return total

    def nadila_tampilkan_item(self):
        bantu = self.top
        while bantu is not None:
            print(f"  - {bantu.menu.nama} x{bantu.jumlah}")
            bantu = bantu.next

# MODUL 2: QUEUE DAPUR (Rista)
class RistaPesananNode:
    def __init__(self, nomor, pelanggan, items, total):
        self.nomor = nomor
        self.pelanggan = pelanggan
        self.items = items      # objek NadilaStack
        self.total = total
        self.next = None
        
class RistaQueue:
    def __init__(self):
        self.head = None
        self.tail = None
        self.jumlah_masuk = 0

    def rista_enqueue(self, pesanan):
        self.jumlah_masuk += 1
        if self.head is None:
            self.head = pesanan
            self.tail = pesanan
        elif self.jumlah_masuk % 3 == 0:   # PRIORITAS: pesanan ke-3, 6, 9
            pesanan.next = self.head
            self.head = pesanan
        else:                              # FIFO biasa
            self.tail.next = pesanan
            self.tail = pesanan

    def rista_dequeue(self):
        if self.head is None:
            return None
        keluar = self.head
        self.head = keluar.next
        if self.head is None:
            self.tail = None
        keluar.next = None
        return keluar

    def rista_peek(self):
        return self.head

    def rista_tampilkan_antrean(self):
        if self.head is None:
            print("Antrean kosong.")
            return
        print(f"Berikutnya: #{self.rista_peek().nomor}")
        bantu = self.head
        while bantu is not None:
            print(f"#{bantu.nomor} {bantu.pelanggan}")
            bantu.items.nadila_tampilkan_item()
            bantu = bantu.next

# MODUL 3B: DOUBLY LINKED LIST STRUK (Rista)
class RistaStrukNode:
    def __init__(self, nomor, pelanggan, items, total):
        self.nomor = nomor
        self.pelanggan = pelanggan
        self.items = items
        self.total = total
        self.prev = None
        self.next = None

class RistaRiwayat:
    def __init__(self):
        self.head = None
        self.tail = None

    def rista_tambah_struk(self, struk):
        if self.head is None:
            self.head = struk
            self.tail = struk
        else:
            struk.prev = self.tail
            self.tail.next = struk
            self.tail = struk

    def rista_navigasi(self):
        sekarang = self.tail
        if sekarang is None:
            print("Belum ada struk.")
            return
        while True:
            print(f"\nStruk #{sekarang.nomor} - {sekarang.pelanggan}")
            sekarang.items.nadila_tampilkan_item()
            print(f"Total: Rp{sekarang.total}")
            pilih = input("[p] sebelumnya, [n] berikutnya, [q] keluar: ").lower()
            if pilih == "q":
                return
            elif pilih == "p" and sekarang.prev is not None:
                sekarang = sekarang.prev
            elif pilih == "n" and sekarang.next is not None:
                sekarang = sekarang.next
            else:
                print("Tidak bisa ke arah itu.")


