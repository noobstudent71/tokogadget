from rest_framework import serializers
from .models import Gadget

class GadgetSerializer(serializers.ModelSerializer):
    # Field ini untuk MENAMPILKAN nama (Read-Only)
    nama_kategori = serializers.CharField(source='kategori.nama_kategori', read_only=True)

    class Meta:
        model = Gadget
        # PENTING: Tambahkan 'kategori' agar bisa DIINPUT
        fields = ['id', 'kategori', 'sku', 'nama_produk', 'nama_kategori', 'harga', 'stok', 'spesifikasi']