from django.urls import path
from . import views

urlpatterns = [
    path('sensors/', views.SensorListCreateView.as_view(), name='sensors-list-create'),
    path('sensors/<int:pk>/', views.SensorRetrieveUpdateView.as_view(), name='sensor-detail-update'),
    path('measurements/', views.MeasurementCreateView.as_view(), name='measurement-create'),
]