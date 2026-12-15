from django.urls import path

from catalog.apps import CatalogConfig
from catalog.views import ProductListView, ProductCreateView, ProductUpdateView, ProductDetailView, ProductDeleteView, \
    CategoryListView, CategoryCreateView, CategoryUpdateView, CategoryDetailView, CategoryDeleteView, ContactsView, \
    CheckoutView, SigninView, ToggleActivity, ProductThanks, ProductAuth
from catalog.views import HomeView

app_name = CatalogConfig.name

urlpatterns = [
    path('', HomeView.as_view(), name='prohome'),
    path('list_product/', ProductListView.as_view(), name='list_product'),
    path('create_product/', ProductCreateView.as_view(), name='create_product'),
    path('edit_product/<int:pk>', ProductUpdateView.as_view(), name='edit_product'),
    path('view_product/<int:pk>', ProductDetailView.as_view(), name='view_product'),
    path('delete_product/<int:pk>', ProductDeleteView.as_view(), name='delete_product'),
    path('list_category/', CategoryListView.as_view(), name='list_category'),
    path('create_category/', CategoryCreateView.as_view(), name='create_category'),
    path('edit_category/<int:pk>', CategoryUpdateView.as_view(), name='edit_category'),
    path('view_category/<int:pk>', CategoryDetailView.as_view(), name='view_category'),
    path('delete_category/<int:pk>', CategoryDeleteView.as_view(), name='delete_category'),
    path('contacts/', ContactsView.as_view(), name='contact'),
    path('activity/<int:pk>/', ToggleActivity.as_view(), name='toggle_activity'),
    path('checkout/', CheckoutView.as_view(), name='checkout'),
    path('signin/', SigninView.as_view(), name='signin'),
    path("thanks", ProductThanks.as_view(), name="thanks"),
    path("need", ProductAuth.as_view(), name="need"),
]