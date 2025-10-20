from django.urls import path, include
from django.conf.urls.static import static
from django.conf import settings
from drf_yasg.views import get_schema_view
from drf_yasg import openapi

schema_view = get_schema_view(
   openapi.Info(
      title="VolWeb API",
      default_version='v3',
      description="Documentation",
      terms_of_service="https://github.com/imb0ru/VolWeb/",
      contact=openapi.Contact(email="marcoferrara1510@gmail.com"),
      license=openapi.License(name="GPL v3 License"),
   ),
   public=True,
)

urlpatterns = [
    path("api/", include("cases.urls")),
    path("api/", include("evidences.urls")),
    path("api/", include("yararulesets.urls")),
    path("api/", include("yararules.urls")),
    path("api/", include("symbols.urls")),
    path("api/", include("volatility_engine.urls")),
    path("core/", include("core.urls")),
    path('swagger<format>/', schema_view.without_ui(cache_timeout=0), name='schema-json'),
    path('swagger/', schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
