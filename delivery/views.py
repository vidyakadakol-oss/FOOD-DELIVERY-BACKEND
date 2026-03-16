from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Order, OrderItem, MenuItem, Restaurant, DeliveryPartner


# Get all orders
@api_view(['GET'])
def get_orders(request):
    orders = Order.objects.all()
    data = []

    for order in orders:
        data.append({
            "id": order.id,
            "customer_name": order.customer_name,
            "status": order.status
        })

    return Response(data)


# Create new order
@api_view(['POST'])
def create_order(request):

    customer_name = request.data.get("customer_name")
    delivery_address = request.data.get("delivery_address")
    restaurant_id = request.data.get("restaurant")

    try:
        restaurant = Restaurant.objects.get(id=restaurant_id)
    except Restaurant.DoesNotExist:
        return Response({"error": "Restaurant not found"})

    order = Order.objects.create(
        customer_name=customer_name,
        delivery_address=delivery_address,
        restaurant=restaurant,
        status="Pending"
    )

    return Response({
        "message": "Order created successfully",
        "order_id": order.id
    })


# Add item to order
@api_view(['POST'])
def add_order_item(request):

    order_id = request.data.get("order")
    menu_item_id = request.data.get("menu_item")
    quantity = request.data.get("quantity")

    try:
        order = Order.objects.get(id=order_id)
        menu_item = MenuItem.objects.get(id=menu_item_id)
    except:
        return Response({"error": "Order or Menu Item not found"})

    order_item = OrderItem.objects.create(
        order=order,
        menu_item=menu_item,
        quantity=quantity
    )

    return Response({
        "message": "Item added to order",
        "order_item_id": order_item.id
    })