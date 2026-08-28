from django.contrib import admin
from .models import Scholarship, RequiredDocument, ApplicationTimeline, SavedScholarship, Application

class RequiredDocumentInline(admin.TabularInline):
    model = RequiredDocument
    extra = 1

class ApplicationTimelineInline(admin.StackedInline):
    model = ApplicationTimeline
    can_delete = False

@admin.register(Scholarship)
class ScholarshipAdmin(admin.ModelAdmin):
    list_display = ('title', 'organization_name', 'deadline', 'funding_type', 'is_sponsored')
    list_filter = ('degree_level', 'funding_type', 'study_destination', 'is_sponsored')
    search_fields = ('title', 'organization_name')
    inlines = [RequiredDocumentInline, ApplicationTimelineInline]