from django.shortcuts import render

# Create your views here.
def IndexView(request):
    return render(request, 'index.html')

def AboutView(request):
    return render(request, 'about.html')

def ProgramView(request):
    return render(request, 'programs.html')

def ContactView(request):
    return render(request, 'contact.html')