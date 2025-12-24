from django.db import models

# Create your models here.

class Message(models.Model):
    phone = models.CharField("شماره موبایل", max_length=11)
    subject = models.CharField("موضوع", max_length=300)
    text = models.TextField("متن پیام")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.subject