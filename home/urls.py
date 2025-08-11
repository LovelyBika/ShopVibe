from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('',views.index,name='index'),
    path('home/',views.index,name='index'),
    path('register/',views.register,name='register'),
    path('logout/',views.logout,name='logout'),
    path('books/<int:booktype>',views.books,name='books'),
    path('books/<int:booktype>/page/<int:page>',views.category_books_paginated,name='books_paginated'),
    path('add/<int:bookid>',views.add,name='add'),
    path('cart/',views.cart,name='cart'),
    path('remove/<int:un_book_id>',views.remove,name='remove'),
    path('confirmation/',views.confirmation,name='confirmation'),
    
    # New API endpoints
    path('api/book/<int:book_id>/',views.book_details_api,name='book_details_api'),
    path('api/cart/count/',views.cart_count_api,name='cart_count_api'),
    path('search/',views.search_books,name='search_books'),
    path('contact/',views.contact,name='contact'),
]
