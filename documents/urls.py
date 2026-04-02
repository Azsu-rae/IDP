from django.urls import path
from . import views

urlpatterns = [
    path('', views.upload_view, name='upload'),
    path('process/', views.process_view, name='process'),
    path('result/<int:pk>/', views.result_view, name='result'),
    path('result/<int:pk>/download/', views.download_result_view, name='download_result'),
    path('history/', views.history_view, name='history'),
]
