from rest_framework.views import APIView
from products.serializers.category import CategorySerializer 
from rest_framework.permissions import IsAuthenticated 
from products.models import Category 
from users.utils import api_response 
from django.shortcuts import get_object_or_404 

# CATEGORY CRUD
class CategoryView(APIView):
    """
    Handles Category creation, listing, updating, and deletion
    """
    permission_classes = [IsAuthenticated]

    def get(self, request):
        """
        Get all categories
        """
        categories = Category.objects.all()
        serializer = CategorySerializer(categories, many=True)
        return api_response(
            data=serializer.data,
            message="Categories fetched successfully"
        )

    def post(self, request):
        """
        Create a category (Admin only)
        """
        if not request.user.role == "admin":
            return api_response(message="Permission denied", success=False, status=403)

        serializer = CategorySerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        category = serializer.save()
        return api_response(
            data=CategorySerializer(category).data,
            message="Category created successfully",
            status=201
        )

    def patch(self, request, category_id):
        """
        Update category details (Admin only)
        """
        if not request.user.role == "admin":
            return api_response(message="Permission denied", success=False, status=403)

        category = get_object_or_404(Category, id=category_id)
        serializer = CategorySerializer(category, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return api_response(
            data=CategorySerializer(category).data,
            message="Category updated successfully"
        )

    def delete(self, request, category_id):
        """
        Delete a category (Admin only)
        """
        if not request.user.role == "admin":
            return api_response(message="Permission denied", success=False, status=403)

        category = get_object_or_404(Category, id=category_id)
        category.delete()
        return api_response(message="Category deleted successfully", status=204)
