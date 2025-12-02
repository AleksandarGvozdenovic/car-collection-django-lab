from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from .views import CarViewSet, BrandViewSet, FeatureViewSet, RegisterView


brand_list = BrandViewSet.as_view({
    "get": "list",
    "post": "create",
})

brand_detail = BrandViewSet.as_view({
    "get": "retrieve",
    "put": "update",
    "patch": "partial_update",
    "delete": "destroy",
})


feature_list = FeatureViewSet.as_view({
    "get": "list",
    "post": "create",
})

feature_detail = FeatureViewSet.as_view({
    "get": "retrieve",
    "put": "update",
    "patch": "partial_update",
    "delete": "destroy",
})


car_list = CarViewSet.as_view({
    "get": "list",
    "post": "create",
})

car_detail = CarViewSet.as_view({
    "get": "retrieve",
    "put": "update",
    "patch": "partial_update",
    "delete": "destroy",
})


urlpatterns = [
    # BRAND
    path("api/brands/", brand_list, name="brand-list"),
    path("api/brands/<int:pk>/", brand_detail, name="brand-detail"),

    # FEATURE
    path("api/features/", feature_list, name="feature-list"),
    path("api/features/<int:pk>/", feature_detail, name="feature-detail"),

    # CAR
    path("api/cars/", car_list, name="car-list"),
    path("api/cars/<int:pk>/", car_detail, name="car-detail"),

    # AUTH
    path("api/auth/register/", RegisterView.as_view(), name="auth-register"),
    path("api/auth/login/", TokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("api/auth/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
]
