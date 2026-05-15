from django import forms
from .models import Cliente
from django.contrib.auth.hashers import make_password

class RegistroForm(forms.ModelForm):

    password = forms.CharField(
        widget=forms.PasswordInput
    )

    class Meta:
        model = Cliente
        fields = [
            'nombre',
            'email',
            'password',
            'telefono',
            'genero',
            'fecha_nacimiento'
        ]

    def save(self, commit=True):
        usuario = super().save(commit=False)

        # ENCRIPTAR PASSWORD
        usuario.password = make_password(
            self.cleaned_data['password']
        )

        if commit:
            usuario.save()

        return usuario


class LoginForm(forms.Form):

    email = forms.EmailField()

    password = forms.CharField(
        widget=forms.PasswordInput
    )