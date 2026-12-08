from django.contrib import admin
from .models import Education, Language, Profile, Project, Skill

admin.site.register(Profile)
admin.site.register(Education)
admin.site.register(Skill)
admin.site.register(Language)
admin.site.register(Project)
