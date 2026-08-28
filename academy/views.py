from django.shortcuts import render
from .models import Webinar, Course, Instructor

def academy_home(request):
    webinars = Webinar.objects.all().order_by('scheduled_date')
    courses = Course.objects.all()
    instructors = Instructor.objects.all()
    
    context = {
        'webinars': webinars,
        'courses': courses,
        'instructors': instructors,
    }
    return render(request, 'academy/home.html', context)