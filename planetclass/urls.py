from django.urls import path
from .views import PlanetClassDelete, PlanetClassList, PlanetClassUpdate, PlanetClassCreate

urlpatterns = [
    path('create/', PlanetClassCreate.as_view()),
    path('', PlanetClassList.as_view()),
    path('/<int:pk>/', PlanetClassUpdate.as_view()),
    path('<int:pk>/', PlanetClassDelete.as_view()),
]
