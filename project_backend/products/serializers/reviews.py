from rest_framework import serializers 
from products.models import ProductReview 

class ProductReviewReadSerializer(serializers.ModelSerializer):
    user = serializers.StringRelatedField()

    class Meta:
        model = ProductReview
        fields = [
            "id",
            "user",
            "rating",
            "text",
        ]
       
class ProductReviewWriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductReview
        fields = ["rating", "text"]
