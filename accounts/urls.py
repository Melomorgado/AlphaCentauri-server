from .views import AccountView, AccountEdit, AccountDelete, AccountCreate
from django.urls import path, include

urlpatterns = [
    path('', AccountView.as_view()),
    path('<int:pk>/', AccountEdit.as_view()),
    path('<int:pk>/', AccountDelete.as_view()),

    path('', AccountCreate.as_view()),
]