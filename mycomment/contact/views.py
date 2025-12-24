from django.shortcuts import render, redirect
from .forms import MessageForm
from .models import Message

def contact_view(request):
    if request.method == 'POST':
        form = MessageForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('success')
    else:
        form = MessageForm()
    
    return render(request, 'contact/contact.html', {'form': form})

def success_view(request):
    return render(request, 'contact/success.html')

