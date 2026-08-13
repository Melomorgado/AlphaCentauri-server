from .views import *
from django.urls import path, include

urlpatterns = [
    path('', RoleView.as_view()),
    path('<int:pk>', RoleEdit.as_view()),
    path('<int:pk>', RoleDelete.as_view()),
    path('', RoleCreate.as_view()),
]