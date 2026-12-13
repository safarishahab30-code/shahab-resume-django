import os
import django

# تنظیم محیط جنگو
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django.setup()

from resume.models import Profile, Education, Skill, Language, Project

print("در حال تزریق داده‌های اولیه به دیتابیس رزومه...")

# ۱. پروفایل
profile, created = Profile.objects.get_or_create(
    email="shahab@example.com",
    defaults={
        "name": "شهاب صفری",
        "title": "توسعه‌دهنده وب و علاقه‌مند به تکنولوژی",
        "bio": (
            "به توسعهٔ وب و یادگیری فناوری‌های نو علاقه‌مندم. در حال یادگیری"
            " Django هستم و این وب‌سایت رزومه را به‌عنوان یکی از پروژه‌های"
            " تمرینی خود طراحی و پیاده‌سازی می‌کنم."
        ),
        "github_url": "https://github.com/",
    },
)
print("✓ پروفایل بررسی شد.")

# ۲. تحصیلات (متناسب با فیلدهای: degree, institution, period, description)
Education.objects.get_or_create(
    degree="کارشناسی مهندسی کامپیوتر",
    institution="تهران غرب",
    defaults={
        "period": "1405",
        "description": "در حال تحصیل در رشتهٔ مهندسی کامپیوتر هستم.",
    },
)
print("✓ تحصیلات بررسی شد.")

# ۳. مهارت‌ها (متناسب با فیلدهای: name, level)
skills_list = [
    ("Python", "زبان برنامه‌نویسی اصلی و قدرتمند"),
    ("Django", "فریمورک وب‌پایتون برای توسعه سریع"),
    ("Git & GitHub", "سیستم کنترل نسخه و مدیریت کد"),
    ("HTML & CSS", "طراحی و ساخت صفحات وب"),
]
for name, lvl in skills_list:
    Skill.objects.get_or_create(name=name, defaults={"level": lvl})
print("✓ مهارت‌ها اضافه شدند.")

# ۴. زبان‌ها (متناسب با فیلدهای: name, level)
langs_list = [
    ("فارسی", "زبان مادری"),
    ("انگلیسی", "تسلط در سطح خواندن متون فنی"),
]
for name, lvl in langs_list:
    Language.objects.get_or_create(name=name, defaults={"level": lvl})
print("✓ زبان‌ها اضافه شدند.")

# ۵. پروژه‌ها (متناسب با فیلدهای: name, description, technologies, url)
projects_list = [
    (
        "وب‌سایت رزومه شخصی (Django)",
        "طراحی و پیاده‌سازی رزومه شخصی با فریمورک جنگو، قابلیت مدیریت از ادمین و خروجی PDF.",
        "Django, Python, HTML/CSS",
        "https://github.com/",
    ),
    (
        "پروژه فروشگاه آنلاین",
        "شبیه‌سازی سیستم فروشگاه با دسته‌بندی محصولات و مفاهیم شی‌گرا.",
        "Python, OOP",
        "https://github.com/",
    ),
]
for name, desc, techs, link in projects_list:
    Project.objects.get_or_create(
        name=name,
        defaults={
            "description": desc,
            "technologies": techs,
            "url": link,
        },
    )
print("✓ پروژه‌ها اضافه شدند.")

print("🎉 تمام داده‌های اولیه با موفقیت در پایگاه داده ثبت شدند!")
