# home/views.py
from django.shortcuts import render
import logging

from django.http import JsonResponse

from .models import Hotel

logger = logging.getLogger(__name__)


def home(request):
    return render(request, "home.html")


def get_hotel(request):
    queryset = Hotel.objects.all()

    sort_by = request.GET.get("sort_by")
    if sort_by == "asc":
        queryset = queryset.order_by("hotel_price")
    elif sort_by == "dsc":
        queryset = queryset.order_by("-hotel_price")

    amount = request.GET.get("amount")
    if amount:
        try:
            amount_val = int(amount)
        except ValueError:
            return JsonResponse({"message": "amount must be a number"}, status=400)
        queryset = queryset.filter(hotel_price__lte=amount_val)

    payload = [
        {
            "name": obj.hotel_name,
            "price": obj.hotel_price,
            "description": obj.hotel_description,
        }
        for obj in queryset
    ]
    return JsonResponse(payload, safe=False)
