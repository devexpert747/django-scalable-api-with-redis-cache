from django.urls import path
from app.views import product_detail, product_update

urlpatterns = [
    path("product/<int:product_id>/", product_detail),
    path("product/<int:product_id>/update/", product_update),
]
