from django.urls import path
from .views import upload_resume_view, resume_result_view

urlpatterns = [
    path("", upload_resume_view, name="upload-resume"),
    path("result/<int:resume_id>/", resume_result_view, name="resume-result"),
]
