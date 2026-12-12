from urllib.parse import quote
from django.conf import settings
from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.csrf import ensure_csrf_cookie
from django.views.decorators.http import require_POST
from .forms import EnquiryForm

@ensure_csrf_cookie
def home(request):
    return render(request, "index.html")

@require_POST
def enquiry(request):
    form = EnquiryForm(request.POST)
    if not form.is_valid():
        error = next(iter(form.errors.values()))[0]
        return JsonResponse({"error": error}, status=400)
    e = form.save()
    text = f"Hi FitZone, I'm {e.name} ({e.phone}). I'm interested in the {e.plan} plan."
    return JsonResponse({"whatsapp": f"https://wa.me/{settings.GYM_WHATSAPP}?text={quote(text)}"})
