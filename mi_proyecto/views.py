from django.http import HttpResponse

def home(request):
    return HttpResponse("<h1>Bienvenido a la API de Mangas!</h1>")
