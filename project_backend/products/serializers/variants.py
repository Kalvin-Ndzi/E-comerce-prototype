from rest_framework import serializers 
from products.models import ProductVariant, ProductImage
from .products import ProductImageSerializer

class ProductVariantImageSerializer(serializers.ModelSerializer):
    """
    Serializer for variant images
    """

    class Meta:
        model = ProductImage
        fields = [
            "id",
            "image",
            "created_at",
        ]
        read_only_fields = ["id", "created_at"]
        
class ProductVariantWriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductVariant
        fields = [
            "id",
            "product",
            "color",
            "size",
            "price",
            "stock",
        ]
        read_only_fields = ["id"]
        
class ProductVariantReadSerializer(serializers.ModelSerializer):
    images = ProductImageSerializer(many=True, read_only=True)

    class Meta:
        model = ProductVariant
        fields = [
            "id",
            "color",
            "size",
            "price",
            "stock",
            "images",
        ]
