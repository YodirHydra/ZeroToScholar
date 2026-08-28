from django.shortcuts import render, get_object_or_404
from .models import Scholarship
from datetime import date

def scholarship_list(request):
    qs = Scholarship.objects.all()
    degree = request.GET.get('degree_level')
    funding = request.GET.get('funding_type')
    destination = request.GET.get('study_destination')
    
    if degree: qs = qs.filter(degree_level=degree)
    if funding: qs = qs.filter(funding_type=funding)
    if destination: qs = qs.filter(study_destination__icontains=destination)

    sponsored = qs.filter(is_sponsored=True)
    regular = qs.filter(is_sponsored=False)
    
    today = date.today()
    for s in sponsored: s.days_left = (s.deadline - today).days if s.deadline else None
    for s in regular: s.days_left = (s.deadline - today).days if s.deadline else None

    context = {
        'sponsored_scholarships': sponsored,
        'scholarships': regular,
        'degrees': Scholarship.DEGREE_CHOICES,
        'fundings': Scholarship.FUNDING_CHOICES,
    }
    return render(request, 'scholarships/list.html', context)

def scholarship_detail(request, pk):
    scholarship = get_object_or_404(Scholarship, pk=pk)
    context = {
        'scholarship': scholarship,
        'documents': scholarship.documents.all(),
        'timeline': getattr(scholarship, 'timeline', None),
    }
    return render(request, 'scholarships/detail.html', context)