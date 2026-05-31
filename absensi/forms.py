from django import forms
from .models import Attendance

from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User


# =========================
# FORM ABSENSI
# =========================
class AttendanceForm(forms.ModelForm):

    class Meta:

        model = Attendance

        fields = ['status']

        widgets = {

            'status': forms.Select(attrs={
                'class': 'form-control'
            })

        }


# =========================
# FORM REGISTER
# =========================
class RegisterForm(UserCreationForm):

    email = forms.EmailField(

        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'Masukkan email'
        })

    )

    username = forms.CharField(

        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Masukkan username'
        })

    )

    password1 = forms.CharField(

        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Masukkan password'
        })

    )

    password2 = forms.CharField(

        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Konfirmasi password'
        })

    )

    class Meta:

        model = User

        fields = [
            'username',
            'email',
            'password1',
            'password2'
        ]


# =========================
# FORM EDIT PROFILE
# =========================
class EditProfileForm(forms.ModelForm):

    email = forms.EmailField(

        widget=forms.EmailInput(attrs={
            'class': 'form-control'
        })

    )

    username = forms.CharField(

        widget=forms.TextInput(attrs={
            'class': 'form-control'
        })

    )

    first_name = forms.CharField(

        required=False,

        widget=forms.TextInput(attrs={
            'class': 'form-control'
        })

    )

    last_name = forms.CharField(

        required=False,

        widget=forms.TextInput(attrs={
            'class': 'form-control'
        })

    )

    class Meta:

        model = User

        fields = [
            'username',
            'email',
            'first_name',
            'last_name'
        ]