from django.contrib import admin
from django.urls import path
from resume.views import contact_view, home, resume_pdf_view, temporary_admin_setup

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", home, name="home"),
    path("contact/", contact_view, name="contact"),
    path("download-pdf/", resume_pdf_view, name="resume_pdf"),
    path("_temporary-admin-setup/", temporary_admin_setup),
]
