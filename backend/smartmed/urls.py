from django.contrib import admin
from django.urls import path, include
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

urlpatterns = [
    path('admin/', admin.site.urls),
    # Auth JWT
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    # Apps
    path('api/usuarios/', include('apps.usuarios.urls')),
    path('api/inventario/', include('apps.inventario.urls')),
    path('api/importaciones/', include('apps.importaciones.urls')),
    path('api/ventas/', include('apps.ventas.urls')),
    path('api/documentos/', include('apps.documentos.urls')),
    path('api/equipos/', include('apps.equipos.urls')),
    path('api/mantenimientos/', include('apps.mantenimientos.urls')),
    path('api/dashboard/', include('apps.dashboard.urls')),
]
