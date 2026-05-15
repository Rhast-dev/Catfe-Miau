from django.shortcuts import redirect, render

app_name = 'home'

def inicio(request):

    if request.session.get('usuario_id'):
        return render(request, 'paginas/inicio.html', {'usuario_nombre': request.session.get('usuario_nombre')})

    return render(request, 'paginas/inicio.html')
