from django.contrib import admin
from .models import Kategori, Gadget, Ulasan

# Mendaftarkan 3 tabel agar muncul di halaman admin
admin.site.register(Kategori)
admin.site.register(Gadget)
admin.site.register(Ulasan)