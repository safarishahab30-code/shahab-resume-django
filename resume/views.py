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
