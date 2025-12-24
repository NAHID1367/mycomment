from django.contrib import admin
from .models import Message

class MessageAdmin(admin.ModelAdmin):
    list_display = ('phone', 'subject', 'created_at')  
    list_filter = ('created_at',)  
    search_fields = ('phone', 'subject') 

admin.site.register(Message, MessageAdmin)
