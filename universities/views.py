from django.shortcuts import render, get_object_or_404
from .models import University

def university_list(request):
    country = request.GET.get('country')
    if country:
        universities = University.objects.filter(country__icontains=country)
    else:
        universities = University.objects.all()
    return render(request, 'universities/list.html', {'universities': universities})

def university_detail(request, pk):
    university = get_object_or_404(University, pk=pk)
    return render(request, 'universities/detail.html', {'university': university})