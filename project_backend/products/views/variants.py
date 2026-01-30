from rest_framework.views import APIView 
from users.permissions import IsAdminUserRole 
from rest_framework.permissions import IsAuthenticated 
from django.shortcuts import get_object_or_404 
from products.serializers.variants import ProductVariantWriteSerializer, ProductVariantReadSerializer
from products.models import Product, ProductVariant
from products.utils import create_variant_images
from users.utils import api_response 

class ProductVariantView(APIView):
    """
    Handles Product Variants (create, update, delete)
    """
    permission_classes = [IsAuthenticated, IsAdminUserRole]

    def post(self, request, product_id):
        """
        Add a variant to a product
        """
        product = get_object_or_404(Product, id=product_id)
        serializer = ProductVariantWriteSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        variant = serializer.save(product=product)

        # handle images if provided
        images = request.FILES.getlist("images")
        create_variant_images(variant, images)

        return api_response(
            data=ProductVariantReadSerializer(variant).data,
            message="Variant added successfully",
            status=201
        )

    def patch(self, request, variant_id):
        """
        Update a variant
        """
        variant = get_object_or_404(ProductVariant, id=variant_id)
        serializer = ProductVariantWriteSerializer(variant, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return api_response(
            data=ProductVariantReadSerializer(variant).data,
            message="Variant updated successfully"
        )

    def delete(self, request, variant_id):
        """
        Delete a variant
        """
        variant = get_object_or_404(ProductVariant, id=variant_id)
        variant.delete()
        return api_response(message="Variant deleted successfully", status=204) 
