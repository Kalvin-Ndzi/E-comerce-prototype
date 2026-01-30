from rest_framework.views import APIView 
from rest_framework.permissions import IsAuthenticated 
from products.models import ProductReview, Product
from users.models import UserRole
from products.serializers.reviews import ProductReviewReadSerializer, ProductReviewWriteSerializer
from django.shortcuts import get_object_or_404 
from users.utils import api_response 
from rest_framework import status 

class ProductReviewView(APIView):
    """
    Manage product reviews.
    """

    permission_classes = [IsAuthenticated]

    def get(self, request, product_id):
        """
        List all reviews for a product.
        """
        product = get_object_or_404(Product, id=product_id)
        reviews = ProductReview.objects.filter(product=product)
        serializer = ProductReviewReadSerializer(reviews, many=True)
        return api_response(
            data=serializer.data,
            message="Product reviews fetched successfully"
        )

    def post(self, request, product_id):
        """
        Add a review to a product.
        A user can only review a product once.
        """
        product = get_object_or_404(Product, id=product_id)

        # Check if user already reviewed this product
        if ProductReview.objects.filter(product=product, user=request.user).exists():
            return api_response(
                message="You have already reviewed this product",
                success=False,
                status=400
            )

        serializer = ProductReviewWriteSerializer(
            data=request.data,
            context={"request": request}
        )
        serializer.is_valid(raise_exception=True)
        serializer.save(user=request.user, product=product)

        return api_response(
            data=serializer.data,
            message="Review added successfully",
            status=201
        ) 
    
class ProductReviewDetailView(APIView):
    """
    Manage a single review.
    """

    permission_classes = [IsAuthenticated]

    def patch(self, request, review_id):
        """
        Update a review (owner only).
        """
        review = get_object_or_404(ProductReview, id=review_id)

        # Only owner can update
        if review.user != request.user:
            return api_response(
                message="You are not allowed to edit this review",
                success=False,
                status=status.HTTP_403_FORBIDDEN
            )

        serializer = ProductReviewWriteSerializer(
            review,
            data=request.data,
            partial=True,  # allow partial updates
            context={"request": request}
        )
        serializer.is_valid(raise_exception=True)
        serializer.save()

        return api_response(
            data=serializer.data,
            message="Review updated successfully"
        )

    def delete(self, request, review_id):
        """
        Delete a review (owner or admin).
        """
        review = get_object_or_404(ProductReview, id=review_id)

        # Owner or admin check
        if review.user != request.user and request.user.role != UserRole.ADMIN:
            return api_response(
                message="You are not allowed to delete this review",
                success=False,
                status=status.HTTP_403_FORBIDDEN
            )

        review.delete()
        return api_response(
            message="Review deleted successfully",
            status=status.HTTP_204_NO_CONTENT
        )