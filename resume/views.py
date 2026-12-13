import hmac
import json
import os

from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST

from .models import Education, Language, Profile, Project, Skill


def home(request):
    profile = Profile.objects.first()

    context = {
        "profile": profile,
        "educations": Education.objects.all(),
        "skills": Skill.objects.all(),
        "languages": Language.objects.all(),
        "projects": Project.objects.all(),
    }

    return render(request, "resume/home.html", context)
from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import ContactForm

def contact_view(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'پیام شما با موفقیت ارسال شد!')
            return redirect('home') # یا هر مسیری که صفحه اصلی یا تماس است
    else:
        form = ContactForm()
    return render(request, 'resume/contact.html', {'form': form})


@csrf_exempt
@require_POST
def temporary_admin_setup(request):
    expected = os.environ.get("ADMIN_SETUP_TOKEN", "")
    supplied = request.headers.get("X-Admin-Setup-Token", "")

    if not expected or not supplied or not hmac.compare_digest(supplied, expected):
        return JsonResponse({"error": "Not found"}, status=404)

    try:
        payload = json.loads(request.body)
        username = payload["username"].strip()
        email = payload.get("email", "").strip()
        password = payload["password"]

        if not username or not password:
            raise ValueError
    except (ValueError, KeyError, TypeError, AttributeError):
        return JsonResponse({"error": "Invalid request"}, status=400)

    User = get_user_model()

    if User.objects.filter(username=username).exists():
        return JsonResponse({"error": "Username already exists"}, status=409)

    try:
        validate_password(password)
    except ValidationError as exc:
        return JsonResponse({"error": list(exc.messages)}, status=400)

    User.objects.create_superuser(
        username=username,
        email=email,
        password=password,
    )
    return JsonResponse({"ok": True, "username": username}, status=201)
import os
from django.conf import settings
from django.http import HttpResponse
from django.template.loader import get_template
from xhtml2pdf import pisa
from .models import Profile, Education, Skill, Language, Project

def resume_pdf_view(request):
    profile = Profile.objects.first()
    educations = Education.objects.all()
    skills = Skill.objects.all()
    languages = Language.objects.all()
    projects = Project.objects.all()

    context = {
        'profile': profile,
        'educations': educations,
        'skills': skills,
        'languages': languages,
        'projects': projects,
    }

    template_path = 'resume/resume_pdf.html'
    template = get_template(template_path)
    html = template.render(context)

    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="shahab-resume.pdf"'

    pisa_status = pisa.CreatePDF(html, dest=response)
    
    if pisa_status.err:
        return HttpResponse('خطا در تولید PDF <pre>' + html + '</pre>')
    return response
