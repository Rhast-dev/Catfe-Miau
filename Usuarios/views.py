from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.hashers import check_password, make_password

from .forms import RegistroForm, LoginForm
from .models import Empleado, Cliente
from home.views import inicio



def registro(request):

    if request.method == 'POST':

        email = request.POST.get('email')

        if Cliente.objects.filter(email=email).exists():

            messages.error(
                request,
                'Ese correo ya está registrado'
            )

            return redirect('registro')

        Cliente.objects.create(

            nombre=request.POST.get('nombre'),

            email=email,

            password=make_password(
                request.POST.get('password')
            ),

            telefono=request.POST.get('telefono'),

            genero=request.POST.get('genero'),

            fecha_nacimiento=request.POST.get(
                'fecha_nacimiento'
            ),
        )

        messages.success(
            request,
            'Cuenta creada correctamente'
        )

        return redirect('Usuarios:login')

    return render(
        request,
        'registro.html'
    )


def login_view(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')

        try:
            # Buscar primero en Cliente
            usuario = Cliente.objects.get(email=email)
        except Cliente.DoesNotExist:
            try:
                # Si no está en Cliente, buscar en Empleado
                usuario = Empleado.objects.get(email=email)
            except Empleado.DoesNotExist:
                messages.error(request, 'El usuario no existe')
                return render(request, 'login.html')

        # Verificar contraseña
        if check_password(password, usuario.password):
            # Login exitoso: guardar en sesión y redirigir al inicio
            request.session['usuario_id'] = usuario.id
            request.session['usuario_nombre'] = usuario.nombre
            return redirect('inicio')  # Asumiendo que 'inicio' es el nombre de tu URL/vista de inicio
        else:
            messages.error(request, 'Contraseña incorrecta')
            return render(request, 'login.html')

    # Si no es POST, mostrar el formulario de login
    return render(request, 'login.html')


def logout_view(request):

    request.session.flush()

    return redirect('inicio')