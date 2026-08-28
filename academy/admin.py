from django.contrib import admin
from .models import Instructor, Webinar, Course

@admin.register(Instructor)
class InstructorAdmin(admin.ModelAdmin):
    list_display = ('name', 'title', 'years_of_experience', 'rating', 'is_active')
    list_filter = ('is_active', 'years_of_experience')
    search_fields = ('name', 'expertise')

admin.site.register(Webinar)
admin.site.register(Course)