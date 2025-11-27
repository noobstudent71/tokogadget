from django.urls import path,include
from rest_framework.routers import DefaultRouter
from .views import GadgetListView, GadgetDetailView, GadgetCreateView, GadgetUpdateView, GadgetDeleteView, GadgetViewSet

# 1. Setting Router
router = DefaultRouter()
# Kita daftarkan endpoint 'gadget'. Nanti otomatis jadi /api/gadget/
router.register(r'api/gadget', GadgetViewSet, basename='api-gadget')

urlpatterns = [
    # Path kosong '' artinya akses ke /inventory/ langsung menampilkan list
    path('', GadgetListView.as_view(), name='gadget-list'),
    path('tambah/', GadgetCreateView.as_view(), name='gadget-create'),
    path('<int:pk>/', GadgetDetailView.as_view(), name='gadget-detail'),
    path('<int:pk>/edit/', GadgetUpdateView.as_view(), name='gadget-update'),
    path('<int:pk>/hapus/', GadgetDeleteView.as_view(), name='gadget-delete'),
    path('', include(router.urls)),
]