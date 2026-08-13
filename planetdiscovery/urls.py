from django.urls import path
from .views import PlanetDiscoveryList, PlanetDiscoveryCreate, PlanetDiscoveryDelete, PlanetDiscoveryEdit

urlpatterns = [
    path('', PlanetDiscoveryList.as_view()),
    path('edit/<int:pk>/', PlanetDiscoveryEdit.as_view()),
    path('delete/<int:pk>/', PlanetDiscoveryDelete.as_view()),
    path('create/', PlanetDiscoveryCreate.as_view()),
]