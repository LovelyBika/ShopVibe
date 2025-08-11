from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from django.db.models import Q
from django.core.paginator import Paginator
from .models import Book, BookCategory, User, Cart, Order
from .forms import RegisterForm, LoginForm
from django.contrib import messages
from django.utils import timezone
import json

def get_cart_count(request):
    """Helper function to get cart count for the current user"""
    if request.session.get('u_id'):
        return Cart.objects.filter(user_id=request.session['u_id']).count()
    return 0

def get_user_context(request):
    """Helper function to get common user context"""
    try:
        if request.session.get('username'):
            user = request.session['username']
            isset = True
        else:
            user = ''
            isset = False
    except:
        user = ''
        isset = False
    
    len_cart = get_cart_count(request)
    categories = BookCategory.objects.all().order_by('name')
    
    return {
        'user': user,
        'isset': isset,
        'len_cart': len_cart,
        'categories': categories
    }

def get_category_image_mapping():
    """Get the mapping of categories to their images"""
    return {
        'Chemistry': {
            'primary_image': 'chemistry_enhanced.jpg',
            'color_theme': '#4CAF50',
            'icon': '🧪',
            'description': 'Enhanced molecular structures with chemical formulas and bonds'
        },
        'React Native': {
            'primary_image': 'reactn_3bSw2Rq.jpg',
            'color_theme': '#61DAFB',
            'icon': '📱',
            'description': 'Mobile app development with React Native'
        },
        'Physics': {
            'primary_image': 'physics_enhanced.jpg',
            'color_theme': '#9C27B0',
            'icon': '⚛️',
            'description': 'Enhanced atomic structure with electron orbits and wave patterns'
        },
        'Technology': {
            'primary_image': 'reactn_08vPOjs.jpg',
            'color_theme': '#FF9800',
            'icon': '💻',
            'description': 'Computer science and engineering'
        },
        'Science': {
            'primary_image': 'science_banner.jpg',
            'color_theme': '#795548',
            'icon': '🔬',
            'description': 'General science and research'
        }
    }

def enhanced_index(request):
    """Enhanced index view with category-based book display"""
    context = get_user_context(request)
    
    # Get featured books from each category
    category_mapping = get_category_image_mapping()
    featured_books = {}
    
    for category_name, image_info in category_mapping.items():
        category = BookCategory.objects.filter(name__iexact=category_name).first()
        if category:
            books = Book.objects.filter(book_category=category.id)[:3]
            if books.exists():
                featured_books[category_name] = {
                    'category': category,
                    'books': books,
                    'image_info': image_info,
                    'book_count': Book.objects.filter(book_category=category.id).count()
                }
    
    # Get all books for general display
    all_books = Book.objects.all()[:8]
    
    context.update({
        'featured_books': featured_books,
        'all_books': all_books,
        'category_mapping': category_mapping,
        'science_banner': 'science_banner.jpg'
    })
    
    # Handle login form
    if request.method == 'POST':
        form_login = LoginForm(request.POST)
        if form_login.is_valid():
            u_name = request.POST['user_name']
            password = request.POST['password']
            
            try:
                t_user = User.objects.get(user_name=u_name, password=password)
                request.session['username'] = u_name
                request.session['u_id'] = t_user.id
                messages.success(request, f'Welcome back, {u_name}!')
                return redirect('/')
            except User.DoesNotExist:
                messages.error(request, 'Invalid username or password')
    else:
        form_login = LoginForm()
    
    context['form'] = form_login
    return render(request, 'home/enhanced_index.html', context)

def enhanced_books(request, booktype):
    """Enhanced books view with advanced filtering and pagination"""
    context = get_user_context(request)
    
    # Get category
    book_c = get_object_or_404(BookCategory, pk=booktype)
    
    # Get books for this category
    books = Book.objects.filter(book_category=booktype)
    
    # Apply filters
    search_query = request.GET.get('q', '')
    sort_by = request.GET.get('sort', 'name_asc')
    price_min = request.GET.get('price_min', '')
    price_max = request.GET.get('price_max', '')
    
    if search_query:
        books = books.filter(
            Q(book_name__icontains=search_query) |
            Q(author_name__icontains=search_query) |
            Q(book_description__icontains=search_query)
        )
    
    if price_min:
        try:
            books = books.filter(book_price__gte=int(price_min))
        except ValueError:
            pass
    
    if price_max:
        try:
            books = books.filter(book_price__lte=int(price_max))
        except ValueError:
            pass
    
    # Apply sorting
    sort_mapping = {
        'name_asc': 'book_name',
        'name_desc': '-book_name',
        'price_low': 'book_price',
        'price_high': '-book_price',
        'date_new': '-id',
        'date_old': 'id'
    }
    
    if sort_by in sort_mapping:
        books = books.order_by(sort_mapping[sort_by])
    
    # Pagination
    paginator = Paginator(books, 12)  # 12 books per page
    page_number = request.GET.get('page', 1)
    page_obj = paginator.get_page(page_number)
    
    # Get category image info
    category_mapping = get_category_image_mapping()
    category_image_info = None
    
    for category_name, image_info in category_mapping.items():
        if category_name.lower() == book_c.name.lower():
            category_image_info = image_info
            break
    
    context.update({
        'show_book': page_obj,
        'book_c': book_c,
        'category_image_info': category_image_info,
        'search_query': search_query,
        'sort_by': sort_by,
        'price_min': price_min,
        'price_max': price_max,
        'page_obj': page_obj,
        'sort_options': [
            {'value': 'name_asc', 'label': 'Name A-Z'},
            {'value': 'name_desc', 'label': 'Name Z-A'},
            {'value': 'price_low', 'label': 'Price Low to High'},
            {'value': 'price_high', 'label': 'Price High to Low'},
            {'value': 'date_new', 'label': 'Newest First'},
            {'value': 'date_old', 'label': 'Oldest First'}
        ]
    })
    
    return render(request, 'home/enhanced_books.html', context)

def category_overview(request):
    """Show overview of all categories with book counts and images"""
    context = get_user_context(request)
    
    category_mapping = get_category_image_mapping()
    categories_with_info = []
    
    for category_name, image_info in category_mapping.items():
        category = BookCategory.objects.filter(name__iexact=category_name).first()
        if category:
            book_count = Book.objects.filter(book_category=category.id).count()
            sample_books = Book.objects.filter(book_category=category.id)[:3]
            
            categories_with_info.append({
                'category': category,
                'book_count': book_count,
                'sample_books': sample_books,
                'image_info': image_info
            })
    
    context.update({
        'categories_with_info': categories_with_info,
        'science_banner': 'science_banner.jpg'
    })
    
    return render(request, 'home/category_overview.html', context)

def advanced_search(request):
    """Advanced search with multiple filters"""
    context = get_user_context(request)
    
    query = request.GET.get('q', '')
    category_id = request.GET.get('category', '')
    price_min = request.GET.get('price_min', '')
    price_max = request.GET.get('price_max', '')
    sort_by = request.GET.get('sort', 'relevance')
    
    books = Book.objects.all()
    
    # Apply search query
    if query:
        books = books.filter(
            Q(book_name__icontains=query) |
            Q(author_name__icontains=query) |
            Q(book_description__icontains=query)
        )
    
    # Apply category filter
    if category_id:
        books = books.filter(book_category=category_id)
    
    # Apply price filters
    if price_min:
        try:
            books = books.filter(book_price__gte=int(price_min))
        except ValueError:
            pass
    
    if price_max:
        try:
            books = books.filter(book_price__lte=int(price_max))
        except ValueError:
            pass
    
    # Apply sorting
    sort_mapping = {
        'relevance': '-id',  # Default: newest first
        'name_asc': 'book_name',
        'name_desc': '-book_name',
        'price_low': 'book_price',
        'price_high': '-book_price',
        'date_new': '-id',
        'date_old': 'id'
    }
    
    if sort_by in sort_mapping:
        books = books.order_by(sort_mapping[sort_by])
    
    # Pagination
    paginator = Paginator(books, 15)
    page_number = request.GET.get('page', 1)
    page_obj = paginator.get_page(page_number)
    
    context.update({
        'books': page_obj,
        'search_query': query,
        'selected_category': category_id,
        'price_min': price_min,
        'price_max': price_max,
        'sort_by': sort_by,
        'page_obj': page_obj,
        'total_results': books.count(),
        'sort_options': [
            {'value': 'relevance', 'label': 'Relevance'},
            {'value': 'name_asc', 'label': 'Name A-Z'},
            {'value': 'name_desc', 'label': 'Name Z-A'},
            {'value': 'price_low', 'label': 'Price Low to High'},
            {'value': 'price_high', 'label': 'Price High to Low'},
            {'value': 'date_new', 'label': 'Newest First'},
            {'value': 'date_old', 'label': 'Oldest First'}
        ]
    })
    
    return render(request, 'home/advanced_search.html', context)

def book_details(request, book_id):
    """Detailed book view with related books"""
    context = get_user_context(request)
    
    book = get_object_or_404(Book, pk=book_id)
    
    # Get related books from same category
    related_books = Book.objects.filter(
        book_category=book.book_category
    ).exclude(id=book_id)[:4]
    
    # Get category image info
    category_mapping = get_category_image_mapping()
    category_image_info = None
    
    try:
        category = BookCategory.objects.get(id=book.book_category)
        for category_name, image_info in category_mapping.items():
            if category_name.lower() == category.name.lower():
                category_image_info = image_info
                break
    except BookCategory.DoesNotExist:
        pass
    
    context.update({
        'book': book,
        'related_books': related_books,
        'category_image_info': category_image_info
    })
    
    return render(request, 'home/book_details.html', context)

# Keep existing functions for compatibility
def register(request):
    """User registration view"""
    context = get_user_context(request)
    
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            # Check if username already exists
            if User.objects.filter(user_name=request.POST['user_name']).exists():
                messages.error(request, 'Username already exists. Please choose a different username.')
                context.update({'form': form, 'error': 'Username already exists'})
                return render(request, 'home/register.html', context)
            
            # Check if email already exists
            if User.objects.filter(email_id=request.POST['email_id']).exists():
                messages.error(request, 'Email already registered. Please use a different email.')
                context.update({'form': form, 'error': 'Email already registered'})
                return render(request, 'home/register.html', context)
            
            new_user = User(
                user_name=request.POST['user_name'],
                email_id=request.POST['email_id'],
                password=request.POST['password'],
                name=request.POST['name'],
                shipping_addr=request.POST['shipping_addr'],
                phone_no=request.POST['phone_no']
            )
            new_user.save()
            messages.success(request, 'Registration successful! Please login with your credentials.')
            return redirect('/')
        else:
            context.update({'form': form, 'errors': form.errors})
            return render(request, 'home/register.html', context)
    else:
        form = RegisterForm()
        context.update({'form': form})
        return render(request, 'home/register.html', context)

def logout(request):
    """User logout view"""
    if request.method == 'POST':
        try:
            del request.session['username']
            del request.session['u_id']
        except:
            pass
    return redirect('/')

def add_to_cart(request, bookid):
    """Add book to cart"""
    if not request.session.get('u_id'):
        messages.error(request, 'Please login to add items to cart')
        return redirect('/')
    
    subject = Book.objects.get(pk=bookid)
    temp_add = Cart(order_item=bookid, user_id=request.session['u_id'])
    temp_add.save()
    
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return JsonResponse({'success': True, 'message': 'Book added to cart!'})
    
    return redirect('/books/{}'.format(subject.book_category))

def cart(request):
    """Cart view"""
    context = get_user_context(request)
    
    if not request.session.get('u_id'):
        messages.error(request, 'Please login to view your cart')
        return redirect('/')
    
    cart_list = []
    total = 0
    book_ref = Cart.objects.filter(user_id=request.session['u_id'])
    
    for book_id in book_ref:
        ref_dic = {}
        t = Book.objects.get(pk=book_id.order_item)
        total = total + t.book_price
        ref_dic['un_book_id'] = t.pk
        ref_dic['book_name'] = t.book_name
        ref_dic['book_price'] = t.book_price
        ref_dic['book_image'] = t.book_image
        ref_dic['book_author'] = t.author_name
        cart_list.append(ref_dic)
    
    amt = total + 50
    context.update({
        'cart_list': cart_list,
        'total': total,
        'amt': amt
    })
    
    return render(request, 'home/cart.html', context)

def remove_from_cart(request, un_book_id):
    """Remove book from cart"""
    if not request.session.get('u_id'):
        return JsonResponse({'success': False, 'message': 'Please login'})
    
    login_user = request.session['u_id']
    Cart.objects.filter(user_id=login_user, order_item=un_book_id).delete()
    
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        updated_count = get_cart_count(request)
        return JsonResponse({'success': True, 'message': 'Item removed from cart!', 'cart_count': updated_count})
    
    return redirect('/cart')

def confirmation(request):
    """Order confirmation view"""
    context = get_user_context(request)
    
    if not request.session.get('u_id'):
        messages.error(request, 'Please login to place an order')
        return redirect('/')
    
    if request.method == 'POST':
        order_list = []
        active_user = request.session['u_id']
        order_books = Cart.objects.filter(user_id=active_user)
        
        for b in order_books:
            order_list.append(b.order_item)
        
        final_str = str(order_list)
        order_confirm_add = Order(
            delivery_user_id=active_user,
            date_placed=timezone.localtime(timezone.now()),
            order_items=final_str
        )
        order_confirm_add.save()
        
        user_info = User.objects.get(pk=active_user)
        order_item_names = []
        order_item_price = []
        
        for oi in order_list:
            product_name = Book.objects.get(pk=oi)
            order_item_names.append(product_name.book_name)
            order_item_price.append(product_name.book_price)
        
        date_of_order = timezone.localtime(timezone.now())
        date_of_delivery = date_of_order + timezone.timedelta(days=7)
        sub = sum(order_item_price)
        
        context.update({
            'user_info': user_info,
            'order_item_names': order_item_names,
            'date': date_of_order,
            'sum': sub,
            'd_date': date_of_delivery
        })
        
        return render(request, 'home/confirmation.html', context)
    
    return redirect('/cart')
