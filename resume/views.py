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
