from django.urls import path
from .views import AnalisarView

urlpatterns = [
    path("analisar/", index.as_view(), name="analisar"),
]