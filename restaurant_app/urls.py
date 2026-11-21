from django.urls import path
from . import site_views

urlpatterns = [
    path('', site_views.home, name='home'),
    path('register/', site_views.register_view, name='register'),
    path('login/', site_views.login_view, name='login'),
    path('logout/', site_views.logout_view, name='logout'),
    path('book/', site_views.book, name='book'),
    path('book/confirmed/<int:booking_id>/', site_views.booking_confirmed, name='booking_confirmed'),
]
