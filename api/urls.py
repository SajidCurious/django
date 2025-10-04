from django.urls import path        # <-- import 'path'
from . import views

urlpatterns = [
    path('countries/', views.country_list),
    path('countries/<int:pk>/', views.country_detail),
]