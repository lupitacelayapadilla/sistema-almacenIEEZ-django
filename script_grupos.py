"""Crea los grupos, permisos y usuarios iniciales del sistema.

Se puede ejecutar de cualquiera de estas dos formas (desde la carpeta que
contiene manage.py), y es seguro correrlo varias veces:

    python script_grupos.py
    python manage.py shell < script_grupos.py

Usuarios que crea (cambia las contraseñas después del primer ingreso):
    administrador / administrador
    manager       / manager
    invitado      / invitado
"""
import os

import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'almacenieez.settings')
django.setup()

from django.contrib.auth.models import Permission, Group, User  # noqa: E402
from django.contrib.contenttypes.models import ContentType  # noqa: E402

from usuario.models import Usuario  # noqa: E402


def crear_grupos():
    administrador_grupo, _ = Group.objects.get_or_create(name='admin_grupo')
    manager_grupo, _ = Group.objects.get_or_create(name='manager_grupo')
    invitado_grupo, _ = Group.objects.get_or_create(name='invitado_grupo')
    print('Crea los grupos')

    content_type = ContentType.objects.get_for_model(Usuario)
    content_type2 = ContentType.objects.get_for_model(User)

    print('asigna content type')
    print('asigna permisos a grupos por content type')

    manager_permiso, _ = Permission.objects.get_or_create(
        codename='manager_permiso',
        content_type=content_type,
        defaults={'name': 'Permiso requerido para managers'},
    )
    invitado_permiso, _ = Permission.objects.get_or_create(
        codename='invitado_permiso',
        content_type=content_type,
        defaults={'name': 'Permiso requerido para invitados'},
    )
    administrador_permiso, _ = Permission.objects.get_or_create(
        codename='administrador_permiso',
        content_type=content_type2,
        defaults={'name': 'Permiso requerido para administradores'},
    )

    administrador_grupo.permissions.add(
        administrador_permiso, manager_permiso, invitado_permiso)
    manager_grupo.permissions.add(manager_permiso, invitado_permiso)
    invitado_grupo.permissions.add(invitado_permiso)

    usuarios = [
        ('administrador', 'ieez admin', 'IEE970215TU3', administrador_grupo),
        ('manager', 'ieez manager', 'IEE970215TU2', manager_grupo),
        ('invitado', 'ieez invitado', 'IEE970215TU1', invitado_grupo),
    ]
    for username, nombre, rfc, grupo in usuarios:
        usuario, creado = Usuario.objects.get_or_create(
            username=username,
            defaults={'first_name': nombre, 'rfc': rfc})
        if creado:
            usuario.set_password(username)
            usuario.save()
        grupo.user_set.add(usuario)
    print('Crea los usuarios')


crear_grupos()
