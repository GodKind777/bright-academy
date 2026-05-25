from django.db import models

class AdmissionEnquiry(models.Model):
    PROGRAM_CHOICES = [
        ('foundation', 'Foundation Program (Ages 3–5)'),
        ('primary', 'Primary School (Grades 1–6)'),
        ('middle', 'Middle School (Grades 7–9)'),
        ('secondary', 'Secondary School (Grades 10–12)'),
        ('summer', 'Summer Enrichment Program'),
        ('online', 'Online Learning Program'),
    ]
    STATUS_CHOICES = [
        ('new', 'New'),
        ('contacted', 'Contacted'),
        ('interview_scheduled', 'Interview Scheduled'),
        ('admitted', 'Admitted'),
        ('waitlisted', 'Waitlisted'),
        ('declined', 'Declined'),
    ]
    parent_name = models.CharField(max_length=100)
    parent_email = models.EmailField()
    parent_phone = models.CharField(max_length=20)
    student_name = models.CharField(max_length=100)
    student_age = models.IntegerField()
    program = models.CharField(max_length=30, choices=PROGRAM_CHOICES)
    start_term = models.CharField(max_length=50, help_text='e.g. September 2025')
    message = models.TextField(blank=True)
    status = models.CharField(max_length=25, choices=STATUS_CHOICES, default='new')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student_name} ({self.program}) – {self.status}"

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Admission Enquiry'
        verbose_name_plural = 'Admission Enquiries'


class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} – {self.subject}"

    class Meta:
        ordering = ['-created_at']
