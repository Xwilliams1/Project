from django import forms
from django.contrib.auth.models import User
from django.utils import timezone
from .models import Restaurant


class CustomerRegistrationForm(forms.Form):
    first_name = forms.CharField(max_length=100, label='First name')
    last_name = forms.CharField(max_length=100, label='Last name')
    email = forms.EmailField(label='Email')
    phone = forms.CharField(max_length=20, required=False, label='Phone')
    password = forms.CharField(widget=forms.PasswordInput, label='Password')
    confirm_password = forms.CharField(widget=forms.PasswordInput, label='Confirm password')

    def clean_email(self):
        email = self.cleaned_data['email'].strip().lower()
        if User.objects.filter(username__iexact=email).exists():
            raise forms.ValidationError('An account with this email already exists.')
        return email

    def clean(self):
        cleaned = super().clean()
        p1 = cleaned.get('password')
        p2 = cleaned.get('confirm_password')
        if p1 and p2 and p1 != p2:
            self.add_error('confirm_password', 'Passwords do not match.')
        return cleaned


class BookingForm(forms.Form):
    OCCASION_CHOICES = [
        ('', 'None'),
        ('Birthday', 'Birthday'),
        ('Anniversary', 'Anniversary'),
        ('Business', 'Business'),
        ('Celebration', 'Celebration'),
        ('Other', 'Other'),
    ]

    ALLERGY_CHOICES = [
        ('Peanuts', 'Peanuts'),
        ('Tree Nuts', 'Tree Nuts'),
        ('Shellfish', 'Shellfish'),
        ('Dairy', 'Dairy'),
        ('Gluten', 'Gluten'),
        ('Eggs', 'Eggs'),
        ('Soy', 'Soy'),
    ]

    SEVERITY_CHOICES = [
        ('Low', 'Mild / Intolerance'),
        ('Medium', 'Moderate'),
        ('High', 'Severe / Anaphylactic'),
    ]

    restaurant = forms.ModelChoiceField(
        queryset=Restaurant.objects.all().order_by('restaurant_name'),
        empty_label='Select a location', label='Location')
    booking_date = forms.DateField(
        label='Date', widget=forms.DateInput(attrs={'type': 'date'}))
    booking_time = forms.TimeField(
        label='Time', widget=forms.TimeInput(attrs={'type': 'time'}))
    guest_count = forms.IntegerField(
        label='Number of guests', min_value=1, max_value=20, initial=2)

    occasion = forms.ChoiceField(
        choices=OCCASION_CHOICES, required=False, label='Occasion')

    no_allergies = forms.BooleanField(
        required=False, initial=True, label='None (No known allergies)')
    allergies = forms.MultipleChoiceField(
        choices=ALLERGY_CHOICES, required=False,
        widget=forms.CheckboxSelectMultiple, label='Common allergies')
    other_allergy = forms.CharField(
        max_length=100, required=False, label='Other allergy (optional)',
        widget=forms.TextInput(attrs={'placeholder': 'e.g. Sesame, Kiwi'}))
    allergy_severity = forms.ChoiceField(
        choices=SEVERITY_CHOICES, required=False, initial='Medium', label='Severity')

    customer_notes = forms.CharField(
        required=False, label='Special requests',
        widget=forms.Textarea(attrs={'rows': 3, 'placeholder': 'Window seat, high chair, dietary details...'}))

    first_name = forms.CharField(max_length=100, label='First name')
    last_name = forms.CharField(max_length=100, label='Last name')
    email = forms.EmailField(label='Email')
    phone = forms.CharField(max_length=20, required=False, label='Phone')
    marketing_consent = forms.BooleanField(
        required=False,
        label='I agree to receive news and offers from the restaurant')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['booking_date'].widget.attrs['min'] = timezone.localdate().isoformat()

    def clean_booking_date(self):
        date = self.cleaned_data['booking_date']
        if date < timezone.localdate():
            raise forms.ValidationError('Please choose a date today or later.')
        return date
