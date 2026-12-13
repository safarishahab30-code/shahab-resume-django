import pytest
from django.test import Client
from resume.models import Profile, Education, Skill, Language, Project

@pytest.mark.django_db
def test_home_page_status():
    client = Client()
    response = client.get('/')
    assert response.status_code in [200, 301, 302]

@pytest.mark.django_db
class TestResumeModels:
    """تست‌های واحد برای مدل‌های اپ رزومه"""

    def test_profile_creation(self):
        profile = Profile.objects.create(
            name="شهاب صفری",
            title="مهندس نرم‌افزار",
            bio="توسعه‌دهنده وب"
        )
        assert profile.name == "شهاب صفری"
        assert str(profile) == "شهاب صفری"

    def test_education_creation(self):
        edu = Education.objects.create(
            degree="کارشناسی",
            institution="دانشگاه",
            period="۱۴۰۱-۱۴۰۵"
        )
        assert "کارشناسی" in str(edu)

    def test_skill_creation(self):
        skill = Skill.objects.create(name="Python", level="پیشرفته")
        assert skill.name == "Python"
        assert str(skill) == "Python"

    def test_language_creation(self):
        lang = Language.objects.create(name="انگلیسی", level="روان")
        assert lang.name == "انگلیسی"

    def test_project_creation(self):
        project = Project.objects.create(
            name="رزومه‌ساز",
            description="پروژه جنگو"
        )
        assert project.name == "رزومه‌ساز"
        assert str(project) == "رزومه‌ساز"
