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

# MODUL 4: QUICK SORT + LAPORAN (Rista) 
class RistaSortNode:
    def __init__(self, kunci, data):
        self.kunci = kunci
        self.data = data
        self.next = None

def rista_salin(head, atribut_kode):
    # Salin ke list baru agar data asli tidak berubah urutannya
    baru = None
    bantu = head
    while bantu is not None:
        kunci = bantu.kode if atribut_kode else bantu.total
        node = RistaSortNode(kunci, bantu)
        node.next = baru
        baru = node
        bantu = bantu.next
    return baru


def rista_quick_sort(head, naik, sambungan=None):
    if head is None:
        return sambungan
    pivot = head
    kiri = None
    kanan = None
    bantu = head.next
    while bantu is not None:          # PARTISI
        sesudah = bantu.next
        if naik:
            ke_kiri = bantu.kunci < pivot.kunci
        else:
            ke_kiri = bantu.kunci > pivot.kunci
        if ke_kiri:
            bantu.next = kiri
            kiri = bantu
        else:
            bantu.next = kanan
            kanan = bantu
        bantu = sesudah
    pivot.next = rista_quick_sort(kanan, naik, sambungan)
    return rista_quick_sort(kiri, naik, pivot)


def rista_tampilkan_menu_urut(menu):
    bantu = rista_quick_sort(rista_salin(menu.head, True), True)
    print("\nMenu urut kode (ascending):")
    while bantu is not None:
        m = bantu.data
        print(f"{m.kode} | {m.nama} | Rp{m.harga} | stok {m.stok}")
        bantu = bantu.next


def rista_tutup_kasir(riwayat):
    bantu = rista_quick_sort(rista_salin(riwayat.head, False), False)
    pendapatan = 0
    with open("laporan_warkop_walikota.txt", "w") as file:
        file.write("LAPORAN WARKOP WALIKOTA (Omzet Terbesar)\n")
        while bantu is not None:
            s = bantu.data
            baris = f"#{s.nomor} | {s.pelanggan} | Rp{s.total}"
            print(baris)
            file.write(baris + "\n")
            pendapatan += s.total
            bantu = bantu.next
        file.write(f"TOTAL PENDAPATAN: Rp{pendapatan}\n")
    print(f"Total Rp{pendapatan}. Laporan tersimpan.")
    

# MENU PESANAN (Nadila) + MENU UTAMA (Bersama)
def nadila_input_angka(pesan):
    teks = input(pesan).strip()
    while not teks.isdecimal():
        teks = input("Harus angka. " + pesan).strip()
    return int(teks)

def nadila_buat_pesanan(menu):
    keranjang = NadilaStack()
    while True:
        menu.nadila_tampilkan_katalog()
        print("\n[1] Tambah item  [2] Undo  [3] Bayar  [4] Batal")
        pilih = input("Pilih: ")
        if pilih == "1":
            item = menu.nadila_cari_menu(nadila_input_angka("Kode menu: "))
            if item is None:
                print("Menu tidak ditemukan.")
                continue
            jumlah = nadila_input_angka("Jumlah: ")
            if jumlah < 1 or jumlah > item.stok:
                print("Jumlah tidak valid atau stok kurang.")
                continue
            item.stok -= jumlah
            keranjang.nadila_push(item, jumlah)
        elif pilih == "2":
            batal = keranjang.nadila_pop()
            if batal is None:
                print("Tidak ada item.")
            else:
                batal.menu.stok += batal.jumlah
                print(f"Undo: {batal.menu.nama} x{batal.jumlah}")
        elif pilih == "3":
            if keranjang.top is None:
                print("Keranjang kosong.")
            else:
                return keranjang
        elif pilih == "4":
            batal = keranjang.nadila_pop()
            while batal is not None:
                batal.menu.stok += batal.jumlah
                batal = keranjang.nadila_pop()
            return None
        if keranjang.top is not None:
            print("\nKeranjang:")
            keranjang.nadila_tampilkan_item()
            print(f"Total: Rp{keranjang.nadila_total_harga()}")


def rista_menu_utama():
    menu = NadilaMenuList()
    menu.nadila_tambah_menu(104, "Kopi Susu Gula Aren", "Minuman", 15000, 10)
    menu.nadila_tambah_menu(102, "Es Teh Tarik", "Minuman", 12000, 8)
    menu.nadila_tambah_menu(107, "Pisang Epe Cokelat Keju", "Makanan", 18000, 5)
    menu.nadila_tambah_menu(101, "Jalangkote (isi 3)", "Makanan", 10000, 12)
    antrean = RistaQueue()
    riwayat = RistaRiwayat()
    nomor = 0
    while True:
        print("\n=== WARKOP WALIKOTA ===")
        print("1. Katalog\n2. Pesanan baru\n3. Lihat antrean\n4. Proses pesanan")
        print("5. Riwayat struk\n6. Menu urut kode\n7. Balik urutan katalog\n8. TUTUP KASIR")
        pilih = input("Pilih: ")
        if pilih == "1":
            menu.nadila_tampilkan_katalog()
        elif pilih == "2":
            nama = input("Nama pelanggan: ")
            keranjang = nadila_buat_pesanan(menu)
            if keranjang is not None:
                nomor += 1
                total = keranjang.nadila_total_harga()
                antrean.rista_enqueue(RistaPesananNode(nomor, nama, keranjang, total))
                riwayat.rista_tambah_struk(RistaStrukNode(nomor, nama, keranjang, total))
                print(f"Lunas. Pesanan #{nomor} masuk antrean.")
        elif pilih == "3":
            antrean.rista_tampilkan_antrean()
        elif pilih == "4":
            selesai = antrean.rista_dequeue()
            if selesai is None:
                print("Antrean kosong.")
            else:
                print(f"Pesanan #{selesai.nomor} selesai dimasak.")
        elif pilih == "5":
            riwayat.rista_navigasi()
        elif pilih == "6":
            rista_tampilkan_menu_urut(menu)
        elif pilih == "7":
            menu.nadila_reverse_list()
            menu.nadila_tampilkan_katalog()
        elif pilih == "8":
            rista_tutup_kasir(riwayat)
            break
        else:
            print("Pilihan tidak ada.")


rista_menu_utama()



