from django.db import models
from django.utils import timezone

class Book(models.Model):
    title = models.CharField(max_length=255)
    author = models.CharField(max_length=255)
    category = models.CharField(max_length=100)
    quantity = models.IntegerField(default=1)
    isbn = models.CharField(max_length=20, blank=True, null=True)

    def __str__(self):
        return self.title

class IssueRecord(models.Model):
    STATUS_CHOICES = (
        ('Issued', 'Issued'),
        ('Returned', 'Returned'),
    )
    student_name = models.CharField(max_length=255)
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    issue_date = models.DateField(default=timezone.now)
    due_date = models.DateField()
    return_date = models.DateField(null=True, blank=True)
    fine = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='Issued')

    def calculate_fine(self):
        if self.return_date and self.return_date > self.due_date:
            days_late = (self.return_date - self.due_date).days
            self.fine = days_late * 5
        elif not self.return_date and timezone.now().date() > self.due_date:
             days_late = (timezone.now().date() - self.due_date).days
             # Note: We might want to update this dynamically in views or just show it.
             # For the database, we'll store what's calculated at return time or when requested.
             return days_late * 5
        else:
            self.fine = 0
        return self.fine

    def __str__(self):
        return f"{self.student_name} - {self.book.title}"
