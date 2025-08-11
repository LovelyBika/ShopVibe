from django.contrib import admin
from .models import Book, BookCategory, User, Cart, Order

# Register your models here.
@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('book_name', 'author_name', 'book_category', 'book_price')
    list_filter = ('book_category', 'book_price')
    search_fields = ('book_name', 'author_name')
    list_per_page = 20

@admin.register(BookCategory)
class BookCategoryAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('user_name', 'email_id', 'name', 'phone_no')
    search_fields = ('user_name', 'email_id', 'name')
    list_filter = ('user_name',)
    list_per_page = 20

@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    list_display = ('user_id', 'order_item')
    list_filter = ('user_id',)
    search_fields = ('user_id',)

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('delivery_user_id', 'date_placed', 'order_items')
    list_filter = ('date_placed',)
    search_fields = ('delivery_user_id',)
    date_hierarchy = 'date_placed'
