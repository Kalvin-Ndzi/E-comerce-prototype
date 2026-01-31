from django.urls import path


from .views.category import CategoryView 
from .views.products import ProductDetailView, ProductView, ProductImageView
from .views.reviews import ProductReviewView, ProductReviewDetailView 
from .views.variants import ProductVariantView 


urlpatterns = [
    path("products/", ProductView.as_view(), name="products"),
    # path("products")
    # path("prduct-detail", ProductDetailView.as_view(), name='product'),
    # path("product-image", ProductImageView.as_view(), name='product-image')
]
