from django.urls import path,include
from rest_framework.urlpatterns import format_suffix_patterns
from rest_framework.authtoken.views import obtain_auth_token 
from . import views
from rest_framework import routers


urlpatterns = [
    path('',views.api_root),
    # Returns a token that clients can send with future authenticated requests.
    path('api/auth/token',obtain_auth_token,name="api_token_login"),
    path('store/', views.StoreList.as_view(), name='store-list'),
    path('store/<int:pk>/', views.StoreDetail.as_view(), name='store-detail'),
    path('users/', views.UserList.as_view(), name='user-list'), 
    path('users/<int:pk>/', views.UserDetail.as_view(), name='user-detail'),
    path('api-auth/', include('rest_framework.urls'))
    
]
urlpatterns = format_suffix_patterns(urlpatterns)