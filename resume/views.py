from django.shortcuts import render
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
