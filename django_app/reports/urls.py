from django.urls import path
from . import views

urlpatterns = [
    path('sync/', views.sync_view),
    path('naive-async/', views.naive_async_view),
    path('true-async/', views.true_async_view),
    path('sync-error/', views.sync_error_view),
    path('resilient-async/', views.resilient_async_view),
]
