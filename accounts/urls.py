from .views import AccountView, AccountEdit, AccountDelete, AccountCreate
from django.urls import path, include

urlpatterns = [
    path('', AccountView.as_view()),
    path('edit/<int:pk>/', AccountEdit.as_view()),
    path('delete/<int:pk>/', AccountDelete.as_view()),

    path('create/', AccountCreate.as_view()),
]