# apps/usuarios/forms.py
from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User
from .models import Perfil, Domicilio

class RegistroForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ["username", "email", "password1", "password2"]

class LoginForm(AuthenticationForm):
    username = forms.CharField(label="Usuario")
    password = forms.CharField(widget=forms.PasswordInput, label="Contraseña")

class PerfilForm(forms.ModelForm):
    email = forms.EmailField(required=True)
    username = forms.CharField(required=True, max_length=150)

    class Meta:
        model = Perfil
        fields = [ "username", "telefono", "fecha_nacimiento", "foto", "email"]
        widgets = {
            "fecha_nacimiento": forms.DateInput(
                attrs={"type": "date", "class": "form-control"}
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.instance and getattr(self.instance, "usuario", None):
            self.fields["email"].initial = self.instance.usuario.email
            self.fields["username"].initial = self.instance.usuario.username


    def clean_username(self):
        username = self.cleaned_data["username"]
        usuario = getattr(self.instance, "usuario", None)
        if usuario:
            if User.objects.filter(username=username).exclude(pk=usuario.pk).exists():
                raise forms.ValidationError("¡Este nombre de usuario ya está en uso!")
        else:
            if User.objects.filter(username=username).exists():
                raise forms.ValidationError("¡Este nombre de usuario ya está en uso!")
        return username


    def save(self, commit=True):
        perfil = super().save(commit=False)
        perfil.usuario.email = self.cleaned_data["email"]
        perfil.usuario.username = self.cleaned_data["username"]
        if commit:
            perfil.usuario.save()
            perfil.save()
        return perfil

class PerfilRegisterForm(forms.ModelForm):
    class Meta:
        model = Perfil
        fields = ["telefono", "fecha_nacimiento", "foto"]

class DomicilioForm(forms.ModelForm):
    class Meta:
        model = Domicilio
        fields = ["usuario", "direccion", "ciudad", "estado", "codigo_postal", "principal"]
