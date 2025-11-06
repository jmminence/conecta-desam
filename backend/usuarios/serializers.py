"""
Serializadores para la API de usuarios
"""
from rest_framework import serializers
from .models import Rol, Usuario
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from rest_framework.exceptions import AuthenticationFailed


class RutTokenObtainPairSerializer(TokenObtainPairSerializer):
    """
    Permite autenticación usando usuario_rut en lugar de username.
    """
    username_field = 'usuario_rut'
    usuario_rut = serializers.CharField()

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Remover el campo 'username' y usar 'usuario_rut'
        self.fields.pop('username', None)

    @classmethod
    def get_token(cls, user):
        token = super().get_token(user)
        # Claims útiles para el frontend
        token['rut'] = user.usuario_rut
        token['nombre'] = user.get_full_name()
        token['rol'] = user.rol.nombre if user.rol else None
        token['is_staff'] = user.is_staff
        token['is_superuser'] = user.is_superuser
        return token
    
    def validate(self, attrs):
        from django.contrib.auth import authenticate
        
        usuario_rut = attrs.get('usuario_rut', '').strip()
        password = attrs.get('password', '')
        
        if not usuario_rut or not password:
            raise AuthenticationFailed('Se requiere usuario_rut y password')
        
        # Intentar autenticación con el RUT tal cual
        user = authenticate(username=usuario_rut, password=password)
        
        if not user:
            # Si falla, intentar normalizando el RUT
            cleaned = usuario_rut.replace('.', '').replace('-', '').upper()
            if len(cleaned) >= 2:
                normalized_rut = f"{cleaned[:-1]}-{cleaned[-1]}"
                user = authenticate(username=normalized_rut, password=password)
        
        if not user:
            raise AuthenticationFailed('Credenciales inválidas')
        
        if not user.is_active:
            raise AuthenticationFailed('Usuario inactivo')
        
        # Guardar el usuario en el serializer para que la vista pueda acceder
        self.user = user
        
        refresh = self.get_token(user)
        
        return {
            'refresh': str(refresh),
            'access': str(refresh.access_token),
        }


class RolSerializer(serializers.ModelSerializer):
    """
    Serializador para el modelo Rol
    """
    class Meta:
        model = Rol
        fields = ['id', 'nombre']
        read_only_fields = ['id']


class UsuarioSerializer(serializers.ModelSerializer):
    """
    Serializador para el modelo Usuario
    """
    rol_nombre = serializers.CharField(source='rol.nombre', read_only=True)
    nombre_completo = serializers.CharField(source='get_full_name', read_only=True)
    password = serializers.CharField(write_only=True, required=False)
    
    class Meta:
        model = Usuario
        fields = [
            'usuario_rut',
            'primer_nombre',
            'segundo_nombre',
            'apellido_paterno',
            'apellido_materno',
            'nombre_completo',
            'email',
            'rol',
            'rol_nombre',
            'is_active',
            'date_joined',
            'last_login',
            'password'
        ]
        read_only_fields = ['date_joined', 'last_login']
        extra_kwargs = {
            'password': {'write_only': True, 'required': False}
        }
    
    def create(self, validated_data):
        """
        Crea un nuevo usuario con contraseña encriptada
        """
        password = validated_data.pop('password', None)
        user = Usuario.objects.create(**validated_data)
        if password:
            user.set_password(password)
            user.save()
        return user
    
    def update(self, instance, validated_data):
        """
        Actualiza un usuario existente
        """
        password = validated_data.pop('password', None)
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        if password:
            instance.set_password(password)
        instance.save()
        return instance


class UsuarioListSerializer(serializers.ModelSerializer):
    """
    Serializador simplificado para listar usuarios
    """
    rol_nombre = serializers.CharField(source='rol.nombre', read_only=True)
    nombre_completo = serializers.CharField(source='get_full_name', read_only=True)
    
    class Meta:
        model = Usuario
        fields = [
            'usuario_rut',
            'nombre_completo',
            'email',
            'rol_nombre',
            'is_active',
            'date_joined'
        ]

