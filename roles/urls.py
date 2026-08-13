from .views import *
from django.urls import path, include

urlpatterns = [
    path('', RoleView.as_view()),
    path('edit/<int:pk>', RoleEdit.as_view()),
    path('delete/<int:pk>', RoleDelete.as_view()),
    path('create/', RoleCreate.as_view()),
]