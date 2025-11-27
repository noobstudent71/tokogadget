from django.urls import reverse_lazy
from django.views.generic import ListView,DetailView, CreateView,UpdateView, DeleteView
from rest_framework import viewsets
from .models import Gadget
from .forms import GadgetForm
from .serializers import GadgetSerializer

class GadgetListView(ListView):
    model = Gadget
    template_name = 'inventory/gadget_list.html'
    context_object_name = 'daftar_gadget'   

class GadgetDetailView(DetailView):
    model = Gadget
    template_name = 'inventory/gadget_detail.html'

class GadgetCreateView(CreateView):
    model = Gadget
    form_class = GadgetForm
    template_name = 'inventory/gadget_form.html'
    success_url = reverse_lazy('gadget-list')

class GadgetUpdateView(UpdateView):
    model = Gadget
    form_class = GadgetForm
    template_name = 'inventory/gadget_form.html' # Kita pakai template form yang sama!
    success_url = reverse_lazy('gadget-list')

# 5. View untuk Hapus Barang (Delete)
class GadgetDeleteView(DeleteView):
    model = Gadget
    template_name = 'inventory/gadget_confirm_delete.html' # Butuh template konfirmasi
    success_url = reverse_lazy('gadget-list')

class GadgetViewSet(viewsets.ModelViewSet):
    """
    API ini otomatis menyediakan fitur:
    GET (List), GET (Detail), POST (Create), PUT (Update), DELETE (Destroy)
    """
    queryset = Gadget.objects.all().order_by('-id')
    serializer_class = GadgetSerializer