"""
URLs para la aplicación de usuarios
"""
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework.response import Response
from rest_framework import status
from .views import RolViewSet, UsuarioViewSet
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView, TokenVerifyView
from .serializers import RutTokenObtainPairSerializer, UsuarioSerializer
from rest_framework_simplejwt.views import TokenObtainPairView as BaseTokenObtainPairView


class RutTokenObtainPairView(BaseTokenObtainPairView):
    serializer_class = RutTokenObtainPairSerializer
    
    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        try:
            serializer.is_valid(raise_exception=True)
            validated_data = serializer.validated_data
            # El serializer.user se establece durante la validación
            user = serializer.user
            user_serializer = UsuarioSerializer(user)
            
            return Response({
                'access': validated_data['access'],
                'refresh': validated_data['refresh'],
                'user': user_serializer.data
            })
        except Exception as e:
            error_msg = str(e)
            if 'Credenciales inválidas' in error_msg or 'Usuario inactivo' in error_msg:
                return Response(
                    {'error': error_msg},
                    status=status.HTTP_401_UNAUTHORIZED
                )
            return Response(
                {'error': 'Error al autenticar', 'detail': error_msg},
                status=status.HTTP_400_BAD_REQUEST
            )

router = DefaultRouter()
router.register(r'roles', RolViewSet, basename='rol')
router.register(r'usuarios', UsuarioViewSet, basename='usuario')

urlpatterns = [
    path('', include(router.urls)),
    # JWT con RUT
    path('token/', RutTokenObtainPairView.as_view(), name='rut_token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='rut_token_refresh'),
    path('token/verify/', TokenVerifyView.as_view(), name='rut_token_verify'),
]

