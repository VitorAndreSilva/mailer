from django.contrib import admin
from django.urls import path
from mailer.views import sendEmail

urlpatterns = [
    path('admin/', admin.site.urls),
    path('send/', sendEmail)
]
