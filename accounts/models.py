from django.db import models
from django.conf import settings
# Create your models here.
from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    ROLE_CHOICES = (
        ('EMPLOYEE', 'Employee'),
        ('HR', 'HR'),
    )
    role = models.CharField(max_length=20, choices=ROLE_CHOICES)


User = settings.AUTH_USER_MODEL

class EmployeeProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone = models.CharField(max_length=15)
    address = models.TextField()
    designation = models.CharField(max_length=100)
    department = models.CharField(max_length=100)

    def __str__(self):
        return self.user.username

class EmployeeDocument(models.Model):
    DOC_TYPE = (
        ('AADHAAR', 'Aadhaar'),
        ('PAN', 'PAN'),
    )

    employee = models.ForeignKey(User, on_delete=models.CASCADE)
    doc_type = models.CharField(max_length=20, choices=DOC_TYPE)
    document_number = models.CharField(max_length=50)
    document_file = models.FileField(upload_to='documents/')
    uploaded_at = models.DateTimeField(auto_now_add=True)


class IDCardRequest(models.Model):
    STATUS_CHOICES = (
        ('SUBMITTED', 'Submitted'),
        ('CHANGES_REQUIRED', 'Changes Required'),
        ('APPROVED', 'Approved'),
        ('PRINTED', 'Printed'),
    )

    employee = models.ForeignKey(User, on_delete=models.CASCADE)
    full_name = models.CharField(max_length=100)
    designation = models.CharField(max_length=100)
    department = models.CharField(max_length=100)
    blood_group = models.CharField(max_length=5)
    status = models.CharField(max_length=30, choices=STATUS_CHOICES, default='SUBMITTED')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.employee} - {self.status}"
    

class IDCardReview(models.Model):
    request = models.ForeignKey(IDCardRequest, on_delete=models.CASCADE, related_name='reviews')
    hr = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)