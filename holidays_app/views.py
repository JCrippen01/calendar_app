from django.shortcuts import render
import os
import requests
from django.http import JsonResponse
# Create your views here.
def holidays(request):
    api_key = os.environ.get("CALENDARIFIC_KEY")
    if not api_key:
        return JsonResponse({"error": "you forgot the key"}, status = 500)

    country = request.GET.get("country", "US")                        
    year = request.GET.get("year", "1983")
    holiday_type = request.GET.get("type", "national")

    endpoint = "https://calendarific.com/api/v2/holidays"
    params = {"api_key": api_key, "country": country, "year": year, "type": holiday_type}

    r = requests.get(endpoint, params=params, timeout=10)
    return JsonResponse(r.json())
