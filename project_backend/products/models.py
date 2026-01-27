from django.db import models
from django.conf import settings

# CATEGORY
class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(unique=True)

    #ALLOW NESTED CATEGORIES
    parent = models.ForeignKey(
        "self",
        null=True,
        blank=True,
        related_name="children",
        on_delete=models.CASCADE,
    )
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name_plural = "Categories"
        ordering = ["name"]

    def __str__(self):
        return self.name

# PRODUCT
class Product(models.Model):
    category = models.ForeignKey(
        Category,
        related_name="products",
        on_delete=models.PROTECT,
    )
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    available = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    discount = models.IntegerField(blank=True, null=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.name
    
#ProductVariant 
class ProductVariant(models.Model):
    product = models.ForeignKey(
        Product,
        related_name = 'ariant',
        on_delete=models.CASCADE
    )
    color = models.CharField(max_length=50)
    size = models.CharField(max_length=50)
    image = models.ImageField(upload_to='products/')
    stock = models.IntegerField() 

#PRODUCT IMAGES
class ProductImage(models.Model):
    product = models.ForeignKey(
        ProductVariant,
        related_name="images",
        on_delete=models.CASCADE,
    )
    image = models.ImageField(upload_to="products/")
    is_primary = models.BooleanField(default=False)

    def __str__(self):
        return f"Image for {self.product.name}"
    
# ProductReview
class ProductReview(models.Model):
    product = models.ForeignKey(
        Product,
        related_name='reiews',
        on_delete=models.CASCADE
        )
    text = models.TextField(null=True, blank=True)
    rating = models.IntegerField(blank=True, null=True)

# ProductHasFreeDeliery: indicates locations for which a product supports free deliery.
class ProductHasFreeDeliery(models.Model):
    product = models.ForeignKey(
        Product,
        related_nale='free_del',
        on_delete=models.CASCADE
    )
    location = models.TextField() # i will link it to the location class when i work on orders instead of textfield