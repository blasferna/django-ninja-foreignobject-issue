from ninja import ModelSchema, NinjaAPI
from .models import Order

api = NinjaAPI()


class OrderSchema(ModelSchema):
    class Meta:
        model = Order
        fields = "__all__"


@api.get("/orders", response=list[OrderSchema])
def list_orders(request):
    return Order.objects.all()
