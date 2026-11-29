from django.urls import path
from .views import AnalisarView

urlpatterns = [
    path("analisar/", AnalisarView.as_view(), name="analisar"),
]