from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from django.views.generic import TemplateView
from django.contrib.staticfiles.urls import staticfiles_urlpatterns

urlpatterns = [
    path("admin/", admin.site.urls),
    # path("login/", auth_views.LoginView.as_view(
    #     template_name="waybills/login.html"
    # ), name="login"),
    # path("logout/", auth_views.LogoutView.as_view(
    #     next_page="/login/"
    # ), name="logout"),
    path("api/waybills/", include("waybills.urls")),
    path("", TemplateView.as_view(template_name="index.html")),
    path("", include("waybills.urls")),
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]

urlpatterns += staticfiles_urlpatterns()