from django.urls import path;	#new
from SApp2 import views;

urlpatterns = [
	path('third/', views.f33),
	path('fourth/', views.f44),
];