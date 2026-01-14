import requests
from django.shortcuts import render , redirect , get_object_or_404
from .models import Resume

FASTAPI_URL = "http://127.0.0.1:8001/analyze"

def upload_resume_view(request):
    if request.method == "POST":
        resume_file = request.FILES.get("resume")
        job_desc = request.POST.get("job_description")

        if not resume_file or not job_desc:
            return render(request, "resumes/upload.html", {
                "error": "Resume and job description are required."
            })

        resume = Resume.objects.create(
            file=resume_file,
            job_description=job_desc
        )

        try:
            with resume.file.open("rb") as f:
                response = requests.post(
                    FASTAPI_URL,
                    files={"file": f},
                    data={"job_desc": job_desc},
                    timeout=60
                )
        except Exception:
            return render(request, "resumes/upload.html", {
                "error": "AI service is not available."
            })

        if response.status_code != 200:
            data = response.json()
            error_detail = data['detail']
            return render(request, "resumes/upload.html", {
                "error": error_detail,
            })

        data = response.json()

        resume.score = data["score"]
        resume.experience_years = data["experience_years"]
        resume.matched_skills = data["matched_skills"]
        resume.missing_skills = data["missing_skills"]
        resume.save()

        return redirect("resume-result", resume_id=resume.id)

    return render(request, "resumes/upload.html")






def resume_result_view(request, resume_id):
    resume = get_object_or_404(Resume, id=resume_id)
    return render(request, "resumes/result.html", {
        "resume": resume
    })

