from rest_framework.decorators import api_view
from rest_framework.response import Response
from .utils import analyze_resume,extract_text_from_pdf
from django.shortcuts import render

@api_view(['GET'])
def test_api(request):
    return Response({"message": "API is working"})


@api_view(['POST'])
def analyze(request):
    resume_file = request.FILES.get("resume")
    job_desc = request.data.get("job_description")

    if not resume_file:
        return Response({"error": "PDF resume is required"}, status=400)

    # 🔥 convert PDF → text
    from .utils import extract_text_from_pdf, analyze_resume

    resume_text = extract_text_from_pdf(resume_file)

    result = analyze_resume(resume_text, job_desc)

    return Response(result)

def home(request):
     print("🔥 HOME VIEW HIT")
     return render(request, "index.html",{"test":"hello"})    