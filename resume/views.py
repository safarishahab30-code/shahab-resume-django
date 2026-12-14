import json
import os

from django.contrib import messages
from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from django.http import HttpResponse, JsonResponse
from django.shortcuts import redirect, render
from django.template.loader import get_template
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST
from xhtml2pdf import pisa
import hmac

from .forms import ContactForm
from .models import Education, Language, Profile, Project, Skill


def home(request):
    context = {
        "profile": Profile.objects.first(),
        "educations": Education.objects.all(),
        "skills": Skill.objects.all(),
        "languages": Language.objects.all(),
        "projects": Project.objects.all(),
    }
    return render(request, "resume/home.html", context)


def contact_view(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "پیام شما با موفقیت ارسال شد!")
            return redirect("home")
    else:
        form = ContactForm()

    return render(request, "resume/contact.html", {"form": form})


def resume_pdf_view(request):
    context = {
        "profile": Profile.objects.first(),
        "educations": Education.objects.all(),
        "skills": Skill.objects.all(),
        "languages": Language.objects.all(),
        "projects": Project.objects.all(),
    }

    template = get_template("resume/resume_pdf.html")
    html = template.render(context)

    response = HttpResponse(content_type="application/pdf")
    response["Content-Disposition"] = 'attachment; filename="shahab-resume.pdf"'

    pdf_status = pisa.CreatePDF(html, dest=response)
    if pdf_status.err:
        return HttpResponse("خطا در تولید PDF", status=500)

    return response
import json
import os
import hmac
from django.contrib.auth import get_user_model
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST

@csrf_exempt
@require_POST
def temporary_admin_setup(request):
    token = request.headers.get("X-Admin-Setup-Token")
    expected_token = os.environ.get("ADMIN_SETUP_TOKEN", "")
    
    if not token or not hmac.compare_digest(token, expected_token):
        return JsonResponse({"error": "Unauthorized"}, status=401)
        
    try:
        data = json.loads(request.body)
        username = data.get("username", "shahab_admin")
        email = data.get("email", "shahab@example.com")
        password = data.get("password")
        
        if not password:
            return JsonResponse({"error": "Password is required"}, status=400)
            
        User = get_user_model()
        if User.objects.filter(username=username).exists():
            return JsonResponse({"error": "User already exists"}, status=409)
            
        User.objects.create_superuser(username=username, email=email, password=password)
        return JsonResponse({"status": "success", "message": f"Superuser '{username}' created successfully"})
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=400)
