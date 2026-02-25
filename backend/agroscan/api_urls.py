from django.urls import include, path
from rest_framework.routers import DefaultRouter

from users.views import AdminTeamViewSet, AdminUserViewSet, RegisterView, me_view
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from classifications.views import ClassificationDetailView, ClassificationListCreateView

router = DefaultRouter()
router.register(r"admin/users", AdminUserViewSet, basename="admin-users")
router.register(r"admin/teams", AdminTeamViewSet, basename="admin-teams")

urlpatterns = [
    # Auth
    path("auth/register/", RegisterView.as_view(), name="register"),
    path("auth/login/", TokenObtainPairView.as_view(), name="token_obtain"),
    path("auth/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
    path("auth/me/", me_view, name="me"),

    # Classifications
    path("classifications/", ClassificationListCreateView.as_view(), name="classifications-list"),
    path("classifications/<int:pk>/", ClassificationDetailView.as_view(), name="classifications-detail"),

    # Admin (router handles /admin/users/ and /admin/teams/)
    path("", include(router.urls)),
]
