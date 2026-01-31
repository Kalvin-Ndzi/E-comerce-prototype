from rest_framework.views import APIView 
from rest_framework.permissions import IsAuthenticated 
from users.permissions import IsAdminUserRole 
from products.serializers.products import ProductDetailSerializer, ProductListSerializer, ProductWriteSerializer
from products.utils import create_default_variant
from users.utils import api_response 
from django.shortcuts import get_object_or_404
from rest_framework import status 
from users.models import UserRole 
from products.models import Product, ProductVariant, ProductImage

class ProductView(APIView):
    """
    Handles Product creation and listing
    """
    permission_classes = [IsAuthenticated, IsAdminUserRole]

    def post(self, request):
        """
        Create a product with optional default variant
        """
        serializer = ProductDetailSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        product = serializer.save()

        # Create default variant if none provided
        if not request.data.get("variants"):
            create_default_variant(product)

        return api_response(
            data=ProductDetailSerializer(product).data,
            message="Product created successfully",
            status=201
        )

    def get(self, request):
        """
        List all products
        """
        products = Product.objects.all()
        serializer = ProductListSerializer(products, many=True)
        return api_response(
            data=serializer.data,
            message="Products fetched successfully"
        )

class ProductDetailView(APIView):
    """
    Retrieve, update, or delete a product.
    Admin-only for update/delete.
    """

    permission_classes = [IsAuthenticated]

    def get(self, request, product_id):
        """
        Get product details including variants, images, reviews
        """
        product = get_object_or_404(Product, id=product_id)
        serializer = ProductDetailSerializer(product)
        return api_response(
            data=serializer.data,
            message="Product details fetched successfully"
        )

    def patch(self, request, product_id):
        """
        Update product fields (Admin only)
        """
        if not request.user.role == "admin":
            return api_response(message="Permission denied", success=False, status=403)

        product = get_object_or_404(Product, id=product_id)
        serializer = ProductWriteSerializer(product, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return api_response(
            data=serializer.data,
            message="Product updated successfully"
        )

    def delete(self, request, product_id):
        """
        Delete a product (Admin only)
        """
        if not request.user.role == "admin":
            return api_response(message="Permission denied", success=False, status=403)

        product = get_object_or_404(Product, id=product_id)
        product.delete()
        return api_response(
            message="Product deleted successfully",
            status=204
        ) 
    
class ProductImageView(APIView):
    """
    Manage product images.
    """
    permission_classes = [IsAuthenticated]

    def post(self, request, variant_id):
        """
        Upload image for a variant.
        """
        variant = get_object_or_404(ProductVariant, id=variant_id)
        print('it is here')
        product = variant.product

        # Only admin or vendor (owner) can upload
        if request.user.role != UserRole.ADMIN and request.user != product.vendor:  # assuming Product has vendor
            return api_response(
                message="You are not allowed to upload images for this product",
                success=False,
                status=status.HTTP_403_FORBIDDEN
            )

        image_file = request.FILES.get("image")
        if not image_file:
            return api_response(
                message="No image provided",
                success=False,
                status=status.HTTP_400_BAD_REQUEST
            )

        is_primary = request.data.get("is_primary", False)
        image_obj = ProductImage.objects.create(
            product=variant,
            image=image_file,
            is_primary=is_primary
        )

        return api_response(
            data={"id": image_obj.id, "image": image_obj.image.url, "is_primary": image_obj.is_primary},
            message="Image uploaded successfully",
            status=status.HTTP_201_CREATED
        )

    def delete(self, request, image_id):
        """
        Delete an image.
        """
        image = get_object_or_404(ProductImage, id=image_id)
        variant = image.product
        product = variant.product

        # Only admin or vendor (owner) can delete
        if request.user.role != UserRole.ADMIN or request.user.role != UserRole.VENDOR:
            return api_response(
                message="You are not allowed to delete this image",
                success=False,
                status=status.HTTP_403_FORBIDDEN
            )

        image.delete()
        return api_response(
            message="Image deleted successfully",
            status=status.HTTP_204_NO_CONTENT
        )
        