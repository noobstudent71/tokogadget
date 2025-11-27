from django import forms
from .models import Gadget

class GadgetForm(forms.ModelForm):
    class Meta:
        model = Gadget
        # Kita tentukan kolom apa saja yang boleh diisi user
        fields = ['kategori', 'sku', 'nama_produk', 'harga', 'stok', 'spesifikasi']
        
        # (Opsional) Styling agar tampilan lebih rapi
        widgets = {
            'sku': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Contoh: LP-001'}),
            'nama_produk': forms.TextInput(attrs={'class': 'form-control'}),
            'spesifikasi': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }