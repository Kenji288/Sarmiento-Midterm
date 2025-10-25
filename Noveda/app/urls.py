from django.urls import path
from .views import (HomePageView, AboutPageView, BlogListView, BlogDetailView, BlogCreateView, BlogUpdateView, BlogDeleteView)


urlpatterns = [
    path('', HomePageView.as_view(), name='home'),
    path('about/', AboutPageView.as_view(), name='about'),
    path('blogs/', BlogListView.as_view(), name='blog'),
    path('blogs/<int:pk>', BlogDetailView.as_view(), name='blog_detail'),
    path('blogs/create', BlogCreateView.as_view(), name='blog_create'),
    path('blogs/<int:pk>/edit', BlogUpdateView.as_view(), name='blog_update'),
    path('blogs/<int:pk>/delete', BlogDeleteView.as_view(), name='blog_delete'),
]
