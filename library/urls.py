from django.urls import path
from . import views

urlpatterns = [
    path('', views.book_list, name='book_list'),
    path('create-book', views.book_create, name='book_create'),
    path('update-book/<int:pk>', views.book_update, name='book_update'),
    path('delete-book/<int:pk>', views.book_delete, name='book_delete'),
]
