from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.core.validators import RegexValidator

from .models import Profile
from .indian_states import INDIAN_STATES_CHOICES


class UserRegisterForm(UserCreationForm):
    email = forms.EmailField()

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']


class UserUpdateForm(forms.ModelForm):
    email = forms.EmailField()

    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email']


class ProfileUpdateForm(forms.ModelForm):
    aadhaar = forms.CharField(
        label='Aadhaar Number',
        max_length=12,
        required=True,
        widget=forms.TextInput(attrs={
            'placeholder': 'Enter 12-digit Aadhaar',
            'maxlength': '12',
            'pattern': '[0-9]{12}',
            'autofocus': True
        }),
        validators=[RegexValidator(regex=r'^[0-9]{12}$', message='Aadhaar must be exactly 12 digits')],
        help_text='12 digits numeric Aadhaar (UIDAI)'
    )
    
    voter_id = forms.CharField(
        label='Voter ID (EPIC)',
        max_length=20,
        required=False,
        widget=forms.TextInput(attrs={
            'placeholder': 'Optional: e.g. ABC1234567',
            'maxlength': '10',
            'pattern': '[A-Z]{3}[0-9]{7}',
            'style': 'text-transform: uppercase;'
        }),
        validators=[RegexValidator(regex=r'^[A-Z]{3}[0-9]{7}$', message='Voter ID format: 3 letters + 7 digits')],
        help_text='Optional. Typical format: 3 letters + 7 digits'
    )
    
    document_issuer = forms.CharField(
        label='Document Issuer / State',
        max_length=100,
        required=False,
        widget=forms.TextInput(attrs={
            'placeholder': 'UIDAI / State / Issuing Authority'
        }),
        help_text='Optional: authority that issued the identity document'
    )
    
    address_1 = forms.CharField(
        label='Address',
        max_length=255,
        required=True,
        widget=forms.TextInput(attrs={'placeholder': 'House number, street'})
    )
    
    address_2 = forms.CharField(
        label='Address 2',
        max_length=255,
        required=False,
        widget=forms.TextInput(attrs={'placeholder': 'Apartment, locality, landmark'})
    )
    
    city = forms.CharField(
        label='City / District',
        max_length=100,
        required=True,
        widget=forms.TextInput(attrs={'placeholder': 'City or district'})
    )
    
    state = forms.ChoiceField(
        label='State',
        choices=INDIAN_STATES_CHOICES,
        required=True,
        widget=forms.Select(attrs={'class': 'form-control'})
    )
    
    pin_code = forms.CharField(
        label='PIN Code',
        max_length=6,
        required=True,
        widget=forms.TextInput(attrs={
            'placeholder': '6-digit PIN code',
            'maxlength': '6',
            'pattern': '[0-9]{6}'
        }),
        validators=[RegexValidator(regex=r'^[0-9]{6}$', message='PIN code must be exactly 6 digits')],
        help_text='6-digit postal PIN code'
    )
    
    def clean_aadhaar(self):
        aadhaar = self.cleaned_data.get('aadhaar', '')
        # Strip spaces and sanitize
        aadhaar = ''.join(filter(str.isdigit, aadhaar))
        if len(aadhaar) != 12:
            raise forms.ValidationError('Aadhaar must be exactly 12 digits')
        return aadhaar
    
    def clean_voter_id(self):
        voter_id = self.cleaned_data.get('voter_id', '')
        if voter_id:
            # Convert to uppercase and trim
            voter_id = voter_id.strip().upper()
            if not voter_id:
                return None
        return voter_id if voter_id else None
    
    def clean_pin_code(self):
        pin_code = self.cleaned_data.get('pin_code', '')
        # Strip spaces and sanitize
        pin_code = ''.join(filter(str.isdigit, pin_code))
        if len(pin_code) != 6:
            raise forms.ValidationError('PIN code must be exactly 6 digits')
        return pin_code

    class Meta:
        model = Profile
        fields = ['image', 'aadhaar', 'voter_id', 'document_issuer', 'address_1', 'address_2', 'city', 'state', 'pin_code']
