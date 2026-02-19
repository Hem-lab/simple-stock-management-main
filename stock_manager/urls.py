from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework.authtoken.views import obtain_auth_token
from django.conf.urls.static import static
from django.conf import settings

from .views import (
    ItemViewSet,
    ShopItemViewSet,
    TransferItemViewSet,
    index,
    get_user,
    transfer_item,
    complete_transfer,
    set_edit_lock_status,
    get_edit_lock_status,
    submit_transfer_request,
    export_data_excel,
    import_data_excel,
    app_config,
)

# ✅ Custom Router (Better detail lookup support)
class PathRouter(DefaultRouter):
    def get_lookup_regex(self, viewset, lookup_prefix=""):
        lookup_field = getattr(viewset, "lookup_field", "pk")
        return r"(?P<%s>.+)" % (lookup_prefix + lookup_field)


# Initialize router
router = PathRouter()
router.register(r"items", ItemViewSet, basename="items")
router.register(r"shop-items", ShopItemViewSet, basename="shop-items")
router.register(r"transfer-items", TransferItemViewSet, basename="transfer-items")


urlpatterns = [

    # ==============================
    # 🌐 WEB ROUTES (Dashboard)
    # ==============================
    path("", index, name="index"),

    # Future-ready routes for dashboard buttons
    path("products/", index, name="product_list"),
    path("categories/", index, name="category_list"),

    # ==============================
    # 🔐 AUTH ROUTES
    # ==============================
    path("auth/user/", get_user, name="get_user"),
    path("auth/token/", obtain_auth_token, name="api_token_auth"),

    # ==============================
    # 📦 API ROUTES
    # ==============================
    path("api/", include(router.urls)),

    path("api/transfer/", transfer_item, name="transfer_item"),
    path("api/submit-transfer-request/", submit_transfer_request, name="submit_transfer_request"),
    path("api/complete-transfer/", complete_transfer, name="complete_transfer"),

    path("api/set_edit_lock_status/", set_edit_lock_status, name="set_edit_lock_status"),
    path("api/get_edit_lock_status/", get_edit_lock_status, name="get_edit_lock_status"),

    path("api/export_data/", export_data_excel, name="export_data_excel"),
    path("api/import_data/", import_data_excel, name="import_data_excel"),

    path("api/app_config/", app_config, name="app_config"),
]


# ==============================
# 📁 Static & Media (Development)
# ==============================
if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
