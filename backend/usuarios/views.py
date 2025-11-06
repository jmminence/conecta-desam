"""
Vistas API para usuarios y roles
"""
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from django.contrib.auth import authenticate
from .models import Rol, Usuario
from .serializers import RolSerializer, UsuarioSerializer, UsuarioListSerializer
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.exceptions import TokenError


class RolViewSet(viewsets.ModelViewSet):
    """
    ViewSet para gestionar roles
    """
    queryset = Rol.objects.all()
    serializer_class = RolSerializer
    permission_classes = [IsAuthenticated]  # Requiere autenticación para gestionar roles


class UsuarioViewSet(viewsets.ModelViewSet):
    """
    ViewSet para gestionar usuarios
    """
    queryset = Usuario.objects.all()
    permission_classes = [IsAuthenticated]  # Requiere autenticación
    
    def get_serializer_class(self):
        """
        Retorna el serializador apropiado según la acción
        """
        if self.action == 'list':
            return UsuarioListSerializer
        return UsuarioSerializer
    
    @action(detail=False, methods=['get'], permission_classes=[AllowAny])
    def me(self, request):
        """
        Retorna la información del usuario autenticado
        """
        if request.user.is_authenticated:
            serializer = UsuarioSerializer(request.user)
            return Response(serializer.data)
        return Response(
            {'error': 'Usuario no autenticado'}, 
            status=status.HTTP_401_UNAUTHORIZED
        )
    
    @action(detail=False, methods=['post'], permission_classes=[AllowAny])
    def login(self, request):
        """
        Login por RUT que retorna pares de tokens (access/refresh) y datos del usuario.
        """
        usuario_rut = request.data.get('usuario_rut')
        password = request.data.get('password')

        if not usuario_rut or not password:
            return Response({'error': 'Se requiere usuario_rut y password'}, status=status.HTTP_400_BAD_REQUEST)

        user = authenticate(username=usuario_rut, password=password)

        if user is None:
            return Response({'error': 'Credenciales inválidas'}, status=status.HTTP_401_UNAUTHORIZED)

        if not user.is_active:
            return Response({'error': 'Usuario inactivo'}, status=status.HTTP_403_FORBIDDEN)

        refresh = RefreshToken.for_user(user)
        serializer = UsuarioSerializer(user)
        return Response({
            'message': 'Login exitoso',
            'access': str(refresh.access_token),
            'refresh': str(refresh),
            'user': serializer.data,
        })

    @action(detail=False, methods=['post'], permission_classes=[IsAuthenticated])
    def logout(self, request):
        """
        Logout seguro: invalida (blacklist) el refresh token enviado.
        Espera { "refresh": "<token>" } en el body.
        """
        refresh_token = request.data.get('refresh')
        if not refresh_token:
            return Response({'error': 'Falta el refresh token'}, status=status.HTTP_400_BAD_REQUEST)
        try:
            token = RefreshToken(refresh_token)
            token.blacklist()
        except TokenError:
            return Response({'error': 'Refresh token inválido'}, status=status.HTTP_400_BAD_REQUEST)
        return Response({'message': 'Logout exitoso'}, status=status.HTTP_200_OK)

