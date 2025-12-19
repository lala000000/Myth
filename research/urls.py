from django.urls import path
from . import views

app_name = 'research'

urlpatterns = [
    path('', views.MythListView.as_view(), name='myth-list'),
    path('myth/<int:pk>/', views.MythDetailView.as_view(), name='myth-detail'),
]
