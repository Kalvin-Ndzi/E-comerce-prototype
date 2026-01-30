from rest_framework import serializers 
from products.models import Product, ProductImage, ProductVariant
from .category import CategorySerializer 

class ProductImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductImage
        fields = [
            "id",
            "image",
            "is_primary",
        ]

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

class ProductDetailSerializer(serializers.ModelSerializer):
    category = CategorySerializer(read_only=True)
    variants = ProductVariantReadSerializer(many=True, read_only=True)
    reviews_count = serializers.IntegerField(source="reviews.count", read_only=True)
    thumbnail = serializers.SerializerMethodField()

    class Meta:
        model = Product
        fields = [
            "id",
            "name",
            "description",
            "category",
            "available",
            "discount",
            "discount_end_date",
            "thumbnail",
            "variants",
            "reviews_count",
            "created_at",
        ]

    def get_thumbnail(self, obj):
        from products.utils import get_thumbnail_img
        return get_thumbnail_img(obj)

class ProductListSerializer(serializers.ModelSerializer):
    thumbnail = serializers.SerializerMethodField()

    class Meta:
        model = Product
        fields = [
            "id",
            "name",
            "price",
            "thumbnail",
        ]

    def get_thumbnail(self, obj):
        from products.utils import get_thumbnail_img
        return get_thumbnail_img(obj)

class ProductWriteSerializer(serializers.ModelSerializer):
    """
    Create / Update product
    """

    class Meta:
        model = Product
        fields = [
            "id",
            "name",
            "description",
            "category",
        ]
        read_only_fields = ["id"]
