from django.urls import path
from core.views import (
    IndicatorApiView,
    IndicatorCaseApiView,
    IndicatorExportApiView,
    IndicatorEvidenceApiView,
    IndicatorTypeListAPIView,
    StatisticsApiView,
)

urlpatterns = [
    path("stix/indicators/", IndicatorApiView.as_view()),
    path("stix/indicators/<int:indicator_id>/", IndicatorApiView.as_view()),
    path("stix/indicators/case/<int:case_id>/", IndicatorCaseApiView.as_view()),
    path(
        "stix/indicators/evidence/<int:evidence_id>/",
        IndicatorEvidenceApiView.as_view(),
    ),
    path("stix/export/<int:case_id>/", IndicatorExportApiView.as_view()),
    path(
        "stix/indicator-types/",
        IndicatorTypeListAPIView.as_view(),
        name="indicator_types",
    ),
    path("statistics/", StatisticsApiView.as_view(), name="statistics"),
]
