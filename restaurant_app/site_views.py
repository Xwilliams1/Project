import uuid
from django.conf import settings
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from django.core.mail import send_mail
from django.db import transaction
from django.shortcuts import render, redirect, get_object_or_404

from .forms import BookingForm, CustomerRegistrationForm
from .models import Restaurant, Customer, Booking, Allergy


def home(request):
    restaurants = Restaurant.objects.all().order_by('restaurant_name')
    return render(request, 'restaurant_app/home.html', {'restaurants': restaurants})


def register_view(request):
    if request.user.is_authenticated:
        return redirect('home')
    if request.method == 'POST':
        form = CustomerRegistrationForm(request.POST)
        if form.is_valid():
            d = form.cleaned_data
            with transaction.atomic():
                user = User.objects.create_user(
                    username=d['email'],
                    email=d['email'],
                    password=d['password'],
                    first_name=d['first_name'],
                    last_name=d['last_name'],
                )
                customer = Customer.objects.filter(email__iexact=d['email']).first()
                if customer is None:
                    Customer.objects.create(
                        user=user,
                        first_name=d['first_name'],
                        last_name=d['last_name'],
                        email=d['email'],
                        phone=d['phone'],
                    )
                else:
                    customer.user = user
                    if d['phone']:
                        customer.phone = d['phone']
                    customer.save()

            login(request, user)
            return redirect('book')
    else:
        form = CustomerRegistrationForm()
    return render(request, 'restaurant_app/register.html', {'form': form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect('home')
    error = None
    if request.method == 'POST':
        email = request.POST.get('email', '').strip().lower()
        password = request.POST.get('password', '')
        user = authenticate(request, username=email, password=password)
        if user is not None:
            login(request, user)
            return redirect(request.GET.get('next') or 'book')
        error = 'Invalid email or password.'
    return render(request, 'restaurant_app/login.html', {'error': error})


def logout_view(request):
    logout(request)
    return redirect('home')


def send_confirmation_email(booking):
    body = (
        f"Hi {booking.customer.first_name},\n\n"
        f"Your reservation is confirmed.\n\n"
        f"Reference: #{booking.id}\n"
        f"Location:  {booking.restaurant.restaurant_name}\n"
        f"Date:      {booking.booking_date:%A %d %B %Y}\n"
        f"Time:      {booking.booking_time:%H:%M}\n"
        f"Guests:    {booking.guest_count}\n\n"
        f"We look forward to seeing you."
    )
    send_mail(
        subject=f"Booking confirmed at {booking.restaurant.restaurant_name}",
        message=body,
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[booking.customer.email],
    )


def book(request):
    customer_profile = None
    if request.user.is_authenticated:
        customer_profile = Customer.objects.filter(user=request.user).first()

    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            d = form.cleaned_data
            try:
                with transaction.atomic():
                    customer = customer_profile or Customer.objects.filter(email__iexact=d['email']).first()
                    if customer is None:
                        customer = Customer.objects.create(
                            user=request.user if request.user.is_authenticated else None,
                            first_name=d['first_name'],
                            last_name=d['last_name'],
                            email=d['email'],
                            phone=d['phone'],
                            marketing_consent=d['marketing_consent'],
                        )
                    else:
                        if not customer.phone and d['phone']:
                            customer.phone = d['phone']
                        if d['marketing_consent']:
                            customer.marketing_consent = True
                        customer.save()

                    if not d.get('no_allergies'):
                        selected_allergies = list(d.get('allergies', []))
                        if d.get('other_allergy'):
                            selected_allergies.append(d['other_allergy'].strip())

                        for item in selected_allergies:
                            if not Allergy.objects.filter(customer=customer, allergy_name__iexact=item).exists():
                                Allergy.objects.create(
                                    allergy_id=f"ALL-{uuid.uuid4().hex[:8].upper()}",
                                    customer=customer,
                                    allergy_name=item,
                                    severity_level=d.get('allergy_severity') or 'Medium',
                                )

                    booking = Booking.objects.create(
                        restaurant=d['restaurant'],
                        customer=customer,
                        booking_date=d['booking_date'],
                        booking_time=d['booking_time'],
                        guest_count=d['guest_count'],
                        occasion=d['occasion'],
                        customer_notes=d['customer_notes'],
                        status='CONFIRMED',
                    )
            except ValidationError as e:
                form.add_error(None, e.messages)
            else:
                send_confirmation_email(booking)
                request.session['last_booking_id'] = booking.id
                return redirect('booking_confirmed', booking_id=booking.id)
    else:
        initial = {}
        if request.GET.get('restaurant'):
            initial['restaurant'] = request.GET['restaurant']
        if customer_profile:
            initial.update({
                'first_name': customer_profile.first_name,
                'last_name': customer_profile.last_name,
                'email': customer_profile.email,
                'phone': customer_profile.phone,
                'marketing_consent': customer_profile.marketing_consent,
            })
            saved_allergies = list(customer_profile.allergies.values_list('allergy_name', flat=True))
            if saved_allergies:
                initial['no_allergies'] = False
                initial['allergies'] = saved_allergies

        form = BookingForm(initial=initial)

    past_bookings = customer_profile.bookings.order_by('-booking_date', '-booking_time')[:5] if customer_profile else []
    restaurants = Restaurant.objects.all()
    return render(request, 'restaurant_app/book.html', {
        'form': form,
        'past_bookings': past_bookings,
        'restaurants': restaurants,
    })


def booking_confirmed(request, booking_id):
    if request.session.get('last_booking_id') != booking_id:
        return redirect('home')
    booking = get_object_or_404(Booking, id=booking_id)
    return render(request, 'restaurant_app/confirmed.html', {'booking': booking})
