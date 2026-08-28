from django.db import models
from django.contrib.auth.models import User

class Scholarship(models.Model):
    DEGREE_CHOICES = [('Bachelor', 'Bachelor'), ('Master', 'Master'), ('PhD', 'PhD'), ('Post-doc', 'Post-doc')]
    FUNDING_CHOICES = [('Fully Funded', 'Fully Funded'), ('Partially Funded', 'Partially Funded'), ('Tuition Only', 'Tuition Only'), ('Stipend', 'Stipend')]
    SUBJECT_CHOICES = [('STEM', 'STEM'), ('Medical', 'Medical'), ('Business', 'Business'), ('Arts', 'Arts'), ('Humanities', 'Humanities')]

    title = models.CharField(max_length=200)
    organization_name = models.CharField(max_length=200)
    country_eligibility = models.CharField(max_length=200, help_text="e.g. Bangladesh, India, All")
    study_destination = models.CharField(max_length=100)
    degree_level = models.CharField(max_length=50, choices=DEGREE_CHOICES)
    funding_type = models.CharField(max_length=50, choices=FUNDING_CHOICES)
    subject_area = models.CharField(max_length=50, choices=SUBJECT_CHOICES)
    funding_amount = models.CharField(max_length=100, blank=True)
    deadline = models.DateField()
    description = models.TextField()
    is_sponsored = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

class RequiredDocument(models.Model):
    scholarship = models.ForeignKey(Scholarship, on_delete=models.CASCADE, related_name='documents')
    document_name = models.CharField(max_length=200)
    is_required = models.BooleanField(default=True)

class ApplicationTimeline(models.Model):
    scholarship = models.OneToOneField(Scholarship, on_delete=models.CASCADE, related_name='timeline')
    submission_date = models.DateField(null=True, blank=True)
    shortlist_date = models.DateField(null=True, blank=True)
    interview_date = models.DateField(null=True, blank=True)
    result_date = models.DateField(null=True, blank=True)

class SavedScholarship(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    scholarship = models.ForeignKey(Scholarship, on_delete=models.CASCADE)
    saved_at = models.DateTimeField(auto_now_add=True)

class Application(models.Model):
    STATUS_CHOICES = [('Under Review', 'Under Review'), ('Shortlisted', 'Shortlisted'), ('Interview', 'Interview'), ('Awarded', 'Awarded'), ('Rejected', 'Rejected')]
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    scholarship = models.ForeignKey(Scholarship, on_delete=models.CASCADE)
    status = models.CharField(max_length=50, choices=STATUS_CHOICES, default='Under Review')
    applied_at = models.DateTimeField(auto_now_add=True)