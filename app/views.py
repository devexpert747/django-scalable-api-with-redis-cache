from django.http import JsonResponse
from app.services.product_service import get_product, update_product
import json

def product_detail(request, product_id):
    product = get_product(product_id)
    if not product:
        return JsonResponse({"error": "Product not found"}, status=404)

    return JsonResponse({
        "id": product.id,
        "name": product.name,
        "price": product.price
    })

def product_update(request, product_id):
    if request.method != "POST":
        return JsonResponse({"error": "Invalid method"}, status=400)

    data = json.loads(request.body)
    product = update_product(product_id, data)

    if not product:
        return JsonResponse({"error": "Product not found"}, status=404)

    return JsonResponse({"message": "Updated"})
