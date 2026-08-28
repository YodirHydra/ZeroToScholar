from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from scholarships.models import SavedScholarship, Application, Scholarship
from accounts.models import Document, StudentProfile

@login_required
def dashboard_home(request):
    profile, created = StudentProfile.objects.get_or_create(user=request.user)
    
    total_fields = 5
    filled_fields = 0
    if profile.country: filled_fields += 1
    if profile.education_level: filled_fields += 1
    if profile.phone_number: filled_fields += 1
    if profile.bio: filled_fields += 1
    if profile.profile_photo: filled_fields += 1
    completion = int((filled_fields / total_fields) * 100)

    saved = SavedScholarship.objects.filter(user=request.user).select_related('scholarship')
    applied = Application.objects.filter(user=request.user).select_related('scholarship')
    recommended = Scholarship.objects.filter(is_sponsored=False).order_by('-created_at')[:3]
    documents = Document.objects.filter(user=request.user)

    if request.method == 'POST':
        if 'scholarship_id' in request.POST:
            sch_id = request.POST.get('scholarship_id')
            sch = Scholarship.objects.get(id=sch_id)
            SavedScholarship.objects.get_or_create(user=request.user, scholarship=sch)
            return redirect('dashboard')
        
        if 'doc_type' in request.POST and request.FILES:
            doc_type = request.POST.get('doc_type')
            file = request.FILES.get('file')
            Document.objects.create(user=request.user, document_type=doc_type, file=file)
            return redirect('dashboard')

    context = {
        'profile': profile, 'completion': completion,
        'saved_scholarships': saved, 'applications': applied,
        'recommended': recommended, 'documents': documents,
    }
    return render(request, 'dashboard/home.html', context)