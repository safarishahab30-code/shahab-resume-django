from django.db import models


class Profile(models.Model):
    name = models.CharField("نام", max_length=100)
    title = models.CharField("عنوان معرفی", max_length=150, blank=True)
    bio= models.TextField("بیوگرافی", blank=True)
    email = models.EmailField("ایمیل", blank=True)
    github_url = models.URLField("لینک گیت‌هاب", blank=True)

    class Meta:
        verbose_name = "اطلاعات شخصی"
        verbose_name_plural = "اطلاعات شخصی"

    def __str__(self):
        return self.name


class ContactMessage(models.Model):
    name = models.CharField(max_length=100, verbose_name="نام فرستنده")
    email = models.EmailField(verbose_name="ایمیل")
    subject = models.CharField(max_length=200, verbose_name="موضوع")
    message = models.TextField(verbose_name="متن پیام")
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="تاریخ ارسال",
    )

    class Meta:
        verbose_name = "پیام تماس"
        verbose_name_plural = "پیام‌های تماس"

    def __str__(self):
        return f"{self.name} - {self.subject}"


class Education(models.Model):
    degree = models.CharField("رشته یا مقطع", max_length=150)
    institution = models.CharField("مرکز آموزشی", max_length=150)
    period = models.CharField("بازه زمانی", max_length=100, blank=True)
    description = models.TextField("توضیحات", blank=True)

    class Meta:
        verbose_name = "تحصیلات"
        verbose_name_plural = "تحصیلات"

    def __str__(self):
        return f"{self.degree} — {self.institution}"


class Skill(models.Model):
    name = models.CharField("مهارت", max_length=100)
    level = models.CharField("سطح یا توضیح", max_length=150, blank=True)

    class Meta:
        verbose_name = "توانایی"
        verbose_name_plural = "توانایی‌ها"

    def __str__(self):
        return self.name


class Language(models.Model):
    name = models.CharField("زبان", max_length=100)
    level = models.CharField("سطح", max_length=100, blank=True)

    class Meta:
        verbose_name = "زبان"
        verbose_name_plural = "زبان‌ها"

    def __str__(self):
        return self.name


class Project(models.Model):
    name = models.CharField("نام پروژه", max_length=150)
    description = models.TextField("توضیحات")
    technologies = models.CharField("فناوری‌ها", max_length=200, blank=True)
    url = models.URLField("لینک پروژه", blank=True)

    class Meta:
        verbose_name = "پروژه"
        verbose_name_plural = "پروژه‌ها"

    def __str__(self):
        return self.name
