from django.contrib.auth import get_user_model
from rest_framework import generics, permissions, status, viewsets
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework_simplejwt.views import TokenObtainPairView

from users.models import Team
from users.serializers import RegisterSerializer, TeamSerializer, UserSerializer

User = get_user_model()


# ------------------------------------------------------------------ #
#  Auth                                                               #
# ------------------------------------------------------------------ #

class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]


@api_view(["GET"])
@permission_classes([permissions.IsAuthenticated])
def me_view(request):
    serializer = UserSerializer(request.user)
    return Response(serializer.data)


# ------------------------------------------------------------------ #
#  Admin — Users CRUD                                                 #
# ------------------------------------------------------------------ #

class IsAdmin(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.role == "admin"


class AdminUserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all().order_by("id")
    serializer_class = UserSerializer
    permission_classes = [IsAdmin]

    def destroy(self, request, *args, **kwargs):
        user = self.get_object()
        if user == request.user:
            return Response({"detail": "Нельзя удалить себя."}, status=status.HTTP_400_BAD_REQUEST)
        return super().destroy(request, *args, **kwargs)


# ------------------------------------------------------------------ #
#  Admin — Teams CRUD                                                 #
# ------------------------------------------------------------------ #

class AdminTeamViewSet(viewsets.ModelViewSet):
    queryset = Team.objects.prefetch_related("members").all().order_by("id")
    serializer_class = TeamSerializer
    permission_classes = [IsAdmin]
