from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import TaskViewSet

# router automatically creates URLS for ViewSet
router = DefaultRouter()
router.register(f'tasks', TaskViewSet, basename='task')

urlpatterns = [
    path('api/', include(router.urls)),
]