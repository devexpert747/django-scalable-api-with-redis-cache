from django.core.cache import cache
from django.conf import settings
from app.models import Product
import logging

logger = logging.getLogger("app")

def get_product(product_id):
    cache_key = f"product_{product_id}"
    product = cache.get(cache_key)

    if product:
        logger.info("CACHE HIT")
        return product

    logger.info("CACHE MISS")

    try:
        product = Product.objects.get(id=product_id)
    except Product.DoesNotExist:
        return None

    cache.set(cache_key, product, timeout=settings.CACHE_TTL)
    return product

def update_product(product_id, data):
    try:
        product = Product.objects.get(id=product_id)
    except Product.DoesNotExist:
        return None

    product.name = data.get("name", product.name)
    product.price = data.get("price", product.price)
    product.save()

    cache.set(f"product_{product_id}", product, timeout=settings.CACHE_TTL)
    return product
