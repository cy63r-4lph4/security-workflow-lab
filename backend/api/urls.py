from django.urls import path
from .views import run_command

urlpatterns = [
    path("run-command/", run_command),
]