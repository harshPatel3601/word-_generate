from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('analytics/', views.analytics_page, name='analytics_page'),
    path('api/predict/', views.predict_api, name='predict_api'),
    path('api/analytics/', views.analytics_api, name='analytics_api'),
]
