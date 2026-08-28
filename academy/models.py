from django.db import models

class Instructor(models.Model):
    name = models.CharField(max_length=100)
    title = models.CharField(max_length=150, blank=True, null=True, help_text="e.g. Associate Professor of AI")
    photo = models.ImageField(upload_to='instructors/', blank=True, null=True)
    bio = models.TextField()
    email = models.EmailField(blank=True, null=True)
    expertise = models.CharField(max_length=200, blank=True, null=True, help_text="Comma separated, e.g. Machine Learning, NLP")
    linkedin_url = models.URLField(blank=True, null=True)
    twitter_url = models.URLField(blank=True, null=True)
    years_of_experience = models.IntegerField(default=0)
    rating = models.DecimalField(max_digits=3, decimal_places=2, default=5.00)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name

class Webinar(models.Model):
    title = models.CharField(max_length=200)
    instructor = models.ForeignKey(Instructor, on_delete=models.CASCADE, related_name='webinars')
    description = models.TextField()
    scheduled_date = models.DateTimeField()
    is_live = models.BooleanField(default=True)

    def __str__(self):
        return self.title

class Course(models.Model):
    title = models.CharField(max_length=200)
    instructor = models.ForeignKey(Instructor, on_delete=models.CASCADE, related_name='courses')
    description = models.TextField()
    price = models.DecimalField(max_digits=6, decimal_places=2)
    thumbnail = models.ImageField(upload_to='course_thumbs/', blank=True, null=True)
    video_url = models.URLField(blank=True, null=True)

    def __str__(self):
        return self.title