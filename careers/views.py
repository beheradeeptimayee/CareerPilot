from django.shortcuts import render,get_object_or_404
from assessments.models import Assessment, AssessmentAttempt
# Create your views here.
from careers.models import Career


def career_list(request):

    careers = Career.objects.filter(is_active=True).select_related('category')
    return render(request,'careers/career_list.html',{  'careers': careers})


def career_detail(request, slug):
    career = get_object_or_404(
        Career.objects.select_related('category').prefetch_related('skills'),
        slug=slug,
        is_active=True
    )

    assessment = Assessment.objects.filter(
        career=career,
        is_active=True
    ).first()

    latest_attempt = None

    if request.user.is_authenticated and assessment:
        latest_attempt = (
            AssessmentAttempt.objects.filter(
                user=request.user,
                assessment=assessment
            )
            .order_by('-started_at', '-id')
            .first()
        )

    return render(
        request,
        'careers/career_detail.html',
        {
            'career': career,
            'assessment': assessment,
            'latest_attempt': latest_attempt,
        }
    )