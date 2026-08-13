from django.urls import path
from .views import PlanetDiscoveryList, PlanetDiscoveryCreate, PlanetDiscoveryDelete, PlanetDiscoveryEdit

urlpatterns = [
    path('', PlanetDiscoveryList.as_view()),
    path('<int:pk>/', PlanetDiscoveryEdit.as_view()),
    path('<int:pk>/', PlanetDiscoveryDelete.as_view()),
    path('', PlanetDiscoveryCreate.as_view()),
]