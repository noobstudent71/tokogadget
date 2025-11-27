from django.db import models

# TABEL 1: Kategori (Jenis Barang)
class Kategori(models.Model):
    nama_kategori = models.CharField(max_length=50)
    deskripsi = models.TextField(blank=True)

    def __str__(self):
        return self.nama_kategori

# TABEL 2: Gadget (Barang Inventaris)
class Gadget(models.Model):
    # Relasi: Satu Kategori punya banyak Gadget (One-to-Many)
    kategori = models.ForeignKey(Kategori, on_delete=models.CASCADE)
    
    sku = models.CharField(max_length=20, unique=True, verbose_name="Kode Barang")
    nama_produk = models.CharField(max_length=100, verbose_name="Nama Produk")
    harga = models.DecimalField(max_digits=12, decimal_places=0, verbose_name="Harga (IDR)")
    stok = models.IntegerField(default=0)
    spesifikasi = models.TextField(blank=True) 

    def __str__(self):
        return self.nama_produk

# TABEL 3: Ulasan (Review Pelanggan)
class Ulasan(models.Model):
    # Relasi: Satu Gadget punya banyak Ulasan (One-to-Many)
    produk = models.ForeignKey(Gadget, on_delete=models.CASCADE, related_name='ulasan')
    
    nama_pelanggan = models.CharField(max_length=100)
    rating = models.IntegerField(choices=[(i, i) for i in range(1, 6)], verbose_name="Bintang (1-5)")
    komentar = models.TextField()
    tanggal_ulasan = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.nama_pelanggan} - {self.produk.nama_produk}"