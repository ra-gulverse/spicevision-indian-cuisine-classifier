from django.urls import path
from .views import ClassifyView, HealthCheckView, CategoriesView

urlpatterns = [
    path('classify/', ClassifyView.as_view(), name='classify'),
    path('health/', HealthCheckView.as_view(), name='health'),
    path('categories/', CategoriesView.as_view(), name='categories'),
]
