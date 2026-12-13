from django.core.management.base import BaseCommand
from resume.models import Profile, Education, Skill, Language, Project


class Command(BaseCommand):
    help = "داده‌های اولیه و نمونه را برای رزومه به پایگاه داده تزریق می‌کند."

    def handle(self, *args, **options):
        self.stdout.write(self.style.WARNING("در حال تزریق داده‌های اولیه به دیتابیس رزومه..."))

        # ۱. اطلاعات شخصی (Profile)
        profile, created = Profile.objects.get_or_create(
            email="shahab@example.com",
            defaults={
                "name": "شهاب صفری",
                "title": "توسعه‌دهنده وب و مهندس نرم‌افزار",
                "bio": "علاقه‌مند به معماری نرم‌افزار، پایتون و جنگو با دقت بالا روی جزئیات.",
                "github_url": "https://github.com/shahab",
            },
        )
        if created:
            self.stdout.write(self.style.SUCCESS("پروفایل اولیه با موفقیت ساخته شد."))
        else:
            self.stdout.write(self.style.NOTICE("پروفایل از قبل موجود بود."))

        # ۲. سوابق تحصیلی (Education)
        educations_data = [
            {
                "degree": "کارشناسی مهندسی کامپیوتر",
                "institution": "دانشگاه تهران غرب",
                "period": "۱۴۰۱ - ۱۴۰۵",
                "description": "تمرکز روی مباحث مهندسی نرم‌افزار، ساختار داده‌ها و وب.",
            }
        ]
        for edu in educations_data:
            obj, obj_created = Education.objects.get_or_create(
                degree=edu["degree"],
                institution=edu["institution"],
                defaults={"period": edu["period"], "description": edu["description"]}
            )
            if obj_created:
                self.stdout.write(self.style.SUCCESS(f"تحصیلات '{edu['degree']}' اضافه شد."))

        # ۳. مهارت‌ها (Skill)
        skills_data = [
            {"name": "Python", "level": "پیشرفته / شی‌گرا"},
            {"name": "Django Framework", "level": "متوسط به بالا / وب‌سرویس"},
            {"name": "Git & GitHub", "level": "کنترل نسخه"},
            {"name": "PostgreSQL", "level": "دیتابیس ابری"},
        ]
        for sk in skills_data:
            obj, obj_created = Skill.objects.get_or_create(
                name=sk["name"],
                defaults={"level": sk["level"]}
            )
            if obj_created:
                self.stdout.write(self.style.SUCCESS(f"مهارت '{sk['name']}' اضافه شد."))

        # ۴. زبان‌ها (Language)
        languages_data = [
            {"name": "فارسی", "level": "زبان مادری"},
            {"name": "انگلیسی", "level": "تسلط بر متون تخصصی"},
        ]
        for lang in languages_data:
            obj, obj_created = Language.objects.get_or_create(
                name=lang["name"],
                defaults={"level": lang["level"]}
            )
            if obj_created:
                self.stdout.write(self.style.SUCCESS(f"زبان '{lang['name']}' اضافه شد."))

        # ۵. پروژه‌ها (Project)
        projects_data = [
            {
                "name": "رزومه‌ساز جنگو",
                "description": "طراحی و توسعه وب‌سایت شخصی و رزومه به همراه پنل ادمین اختصاصی و دیتابیس ابری.",
                "technologies": "Django, PostgreSQL, Render, Git",
                "url": "https://shahab-resume-django-org.onrender.com/",
            }
        ]
        for prj in projects_data:
            obj, obj_created = Project.objects.get_or_create(
                name=prj["name"],
                defaults={
                    "description": prj["description"],
                    "technologies": prj["technologies"],
                    "url": prj["url"],
                }
            )
            if obj_created:
                self.stdout.write(self.style.SUCCESS(f"پروژه '{prj['name']}' اضافه شد."))

        self.stdout.write(self.style.SUCCESS("✨ تمام داده‌های اولیه با موفقیت در دیتابیس ثبت شدند!"))
