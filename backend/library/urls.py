from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import BookViewSet, ChangePasswordView, IssueRecordViewSet

router = DefaultRouter()
router.register(r'books', BookViewSet)
router.register(r'issues', IssueRecordViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('change-password/', ChangePasswordView.as_view()),
]
