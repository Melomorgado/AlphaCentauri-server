from django.urls import path
from .views import AccountListCreateView, RoleListCreateView, AccountListDetailView, PlanetDiscoveryCreateView, RoleListDetailView, PlanetDiscoveryDetailView, PlanetClassDetailView
from accounts import views
urlpatterns = [
    path('accounts/', AccountListCreateView.as_view()),
    path('roles/', RoleListCreateView.as_view()),
    path('planetclass/', views.PlanetClassCreateView.as_view()),
    path('planetdiscovery/', PlanetDiscoveryCreateView.as_view()),
    path('accounts/<int:id>/', AccountListDetailView.as_view()),
    path('roles/<int:id>/', RoleListDetailView.as_view()),
    path('planetdiscovery/<int:id>/', PlanetDiscoveryDetailView.as_view()),
    path('planetclass/<int:id>/', PlanetClassDetailView.as_view())

]
