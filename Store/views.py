from django.contrib.auth.models import User
from rest_framework import filters, generics
from rest_framework.decorators import api_view
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from rest_framework.response import Response
from rest_framework.reverse import reverse

from .pagination import CustomPageNumberPagination
from .models import Store
from .permissions import IsOwnerOrReadOnly
from .serializers import StoreSerializer, UserSerializer

# Create your views here.
@api_view(["GET"])
def api_root(request, format=None):
    # Give clients named entry points instead of requiring them to remember URLs.
    return Response(
        {
            "users": reverse("user-list", request=request, format=format),
            "stores": reverse("store-list", request=request, format=format),
        }
    )

class StoreList(generics.ListCreateAPIView):
    queryset = Store.objects.all()
    serializer_class = StoreSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    pagination_class = CustomPageNumberPagination
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["name", "description"]
    ordering_fields = ["name", "price", "created_at"]
    ordering = ["-created_at"]

    def perform_create(self, serializer):
        # A store belongs to the logged-in user; clients cannot choose another owner.
        serializer.save(user=self.request.user)

class StoreDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Store.objects.all()
    serializer_class = StoreSerializer
    permission_classes = (
        IsOwnerOrReadOnly,
        IsAuthenticatedOrReadOnly,
    )


class UserList(generics.ListAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer


class UserDetail(generics.RetrieveAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
