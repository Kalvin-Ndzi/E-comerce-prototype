from django.contrib import admin
from .models import Product,ProductFreeDelivery,ProductImage,ProductReview,ProductVariant, Category

# Register your models here.
admin.site.register(Product)
admin.site.register(ProductFreeDelivery)
admin.site.register(ProductImage)
admin.site.register(ProductVariant)
admin.site.register(ProductReview)
admin.site.register(Category)