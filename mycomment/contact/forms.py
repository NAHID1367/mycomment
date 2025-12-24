from django import forms
from .models import Message

class MessageForm(forms.ModelForm):
    class Meta:
        model = Message
        fields = ['phone', 'subject', 'text']
        widgets = {
            'phone': forms.TextInput(attrs={'placeholder': 'شماره موبایل'}),
            'subject': forms.TextInput(attrs={'placeholder': 'موضوع'}),
            'text': forms.Textarea(attrs={'placeholder': 'متن پیام'}),
        }