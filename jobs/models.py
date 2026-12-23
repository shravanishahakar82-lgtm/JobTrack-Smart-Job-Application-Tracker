from django.db import models
from django.conf import settings
from django.utils import timezone


class Job(models.Model):

    STATUS_CHOICES = [
        ('Wishlist', 'Wishlist'),
        ('Applied', 'Applied'),
        ('Pending', 'Pending'),
        ('Online Assessment', 'Online Assessment'),
        ('Interview', 'Interview Scheduled'),
        ('Selected', 'Selected'),
        ('Rejected', 'Rejected'),
        ('Withdrawn', 'Withdrawn'),
    ]

    JOB_TYPE_CHOICES = [
        ('Full-time', 'Full-time'),
        ('Part-time', 'Part-time'),
        ('Internship', 'Internship'),
        ('Contract', 'Contract'),
        ('Remote', 'Remote'),
        ('Hybrid', 'Hybrid'),
    ]

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    company_name = models.CharField(max_length=100)

    job_role = models.CharField(max_length=100)

    location = models.CharField(max_length=100)

    job_type = models.CharField(
        max_length=50,
        choices=JOB_TYPE_CHOICES
    )

    salary = models.CharField(
        max_length=50,
        blank=True
    )

    status = models.CharField(
        max_length=30,
        choices=STATUS_CHOICES,
        default='Applied'
    )

    applied_date = models.DateField(
        default=timezone.localdate
    )

    interview_date = models.DateField(
        blank=True,
        null=True
    )

    job_link = models.URLField(blank=True)

    notes = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.job_role} at {self.company_name}"