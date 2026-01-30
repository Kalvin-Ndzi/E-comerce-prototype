from django.db import transaction
from django.db.models import Min
from django.core.exceptions import ValidationError

from .models import ProductVariant, ProductImage


def create_default_variant(product):
    """
    Creates a default variant for a product.
    Used when a product is created without explicit variants.
    """

    return ProductVariant.objects.create(
        product=product,
        color="default",
        size="default",
        price=product.price,
        stock=0,
    )

def create_variant_images(variant, images):
    """
    Takes a variant and a list of image files,
    and creates ProductImage objects for each.
    """

    if not images:
        return []

    image_objects = []

    for index, image in enumerate(images):
        image_objects.append(
            ProductImage(
                product=variant,
                image=image,
                is_primary=(index == 0)
            )
        )

    ProductImage.objects.bulk_create(image_objects)
    return image_objects

def get_variant_options(product):
    """
    Returns available variant options for a product.
    Example response:
    {
        "colors": ["red", "blue"],
        "sizes": ["S", "M", "L"]
    }
    """

    variants = product.variant.all()  # NOTE: typo in related_name (we'll fix later)

    colors = set()
    sizes = set()

    for variant in variants:
        if variant.color:
            colors.add(variant.color)
        if variant.size:
            sizes.add(variant.size)

    return {
        "colors": sorted(colors),
        "sizes": sorted(sizes),
    }

@transaction.atomic
def update_variant_stock(variant, quantity):
    """
    Updates stock level for a variant.
    Quantity can be positive (restock) or negative (purchase).
    """

    if variant.stock + quantity < 0:
        raise ValidationError("Insufficient stock")

    variant.stock += quantity
    variant.save(update_fields=["stock"])

    return variant.stock

def get_thumbnail_img(product):
    primary_image = ProductImage.objects.filter(
        product__product=product,
        is_primary=True
    ).select_related("product").first()

    if primary_image:
        return primary_image.image.url

    image = ProductImage.objects.filter(
        product__product=product
    ).select_related("product").first()

    return image.image.url if image else None
