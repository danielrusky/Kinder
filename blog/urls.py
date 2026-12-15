
from django.urls import path

from blog import views

app_name = 'blog'

urlpatterns = [
    path('<int:pk>/', views.BlogDetailView.as_view(), name='blog_detail'),
]