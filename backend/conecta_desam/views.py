"""
Vistas básicas para conecta_desam
"""
from django.http import JsonResponse, HttpResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods


def index(request):
    """
    Vista de bienvenida para la raíz del proyecto
    """
    return JsonResponse({
        'message': 'Bienvenido a Conecta DESAM API',
        'version': '1.0.0',
        'endpoints': {
            'admin': '/admin/',
            'api': '/api/',
            'test': '/api/test/',
        }
    })


@csrf_exempt
@require_http_methods(["GET"])
def api_root(request):
    """
    Vista raíz de la API que muestra información sobre los endpoints disponibles
    """
    return JsonResponse({
        'message': 'Conecta DESAM API',
        'version': '1.0.0',
        'endpoints': {
            'test': '/api/test/',
            'usuarios': '/api/usuarios/',
            'roles': '/api/usuarios/roles/',
            'login': '/api/usuarios/login/',
            'me': '/api/usuarios/me/',
        },
        'documentation': 'Usa los endpoints listados para interactuar con la API'
    })


@csrf_exempt
@require_http_methods(["GET"])
def test_api(request):
    """
    Endpoint de prueba para verificar la conexión con el frontend
    """
    return JsonResponse({
        'status': 'success',
        'message': 'Conexión exitosa con el backend Django',
        'version': '1.0.0',
        'backend': 'Django REST Framework',
        'frontend': 'React',
        'endpoints': {
            'admin': '/admin/',
            'api': '/api/',
            'test': '/api/test/',
        }
    })


@require_http_methods(["GET"])
def favicon_view(request):
    """
    Vista para servir el favicon y evitar errores 404
    """
    # Retorna un favicon vacío (1x1 pixel transparente en formato ICO)
    # Esto evita el error 404 sin necesidad de un archivo real
    favicon_data = b'\x00\x00\x01\x00\x01\x00\x10\x10\x00\x00\x01\x00\x20\x00\x68\x04\x00\x00\x16\x00\x00\x00\x28\x00\x00\x00\x10\x00\x00\x00\x20\x00\x00\x00\x01\x00\x20\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
    response = HttpResponse(favicon_data, content_type='image/x-icon')
    return response

