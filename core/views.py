from django.shortcuts import render

def home(request):
    """Homepage view"""
    return render(request, 'core/home.html')

def menu(request):
    """Menu page view"""
    context = {
        'title': 'Our Menu'
    }
    return render(request, 'core/menu.html', context)

def order_track(request):
    """Order tracking page view"""
    return render(request, 'core/order_track.html')

def reservation(request):
    """Reservation page view"""
    return render(request, 'core/reservation.html')

def contact(request):
    """Contact page view"""
    return render(request, 'core/contact.html')

def cart(request):
    """Shopping cart view"""
    return render(request, 'core/cart.html')