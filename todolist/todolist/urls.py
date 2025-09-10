from django.contrib import admin
from django.urls import path, include
from rest_framework import permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi
from drf_spectacular.views import SpectacularAPIView


schema_view = get_schema_view(
    openapi.Info(
        title="Penny Wise API",
        default_version='v1',
        description="API Penny Wise finance manager",
    ),
    public=True,
    permission_classes=(permissions.AllowAny,),
)

urlpatterns = [
    path("schema/", SpectacularAPIView.as_view(), name="schema"),
    path("docs/", schema_view.with_ui('swagger', cache_timeout=0), name="schema-swagger-ui"),
    path("api/", include("api.urls")),
    path("admin/", admin.site.urls),
]
