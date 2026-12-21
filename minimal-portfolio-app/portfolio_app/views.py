from django.shortcuts import render

# Create your views here.
def index(request):
    return render(request, 'index.html')

def about(request):
    return render(request, 'about.html')

def projects(request):
    return render(request, 'projects.html')

def contact(request):
    return render(request, 'contact.html')

def login(request):
    if( request.method == 'POST'):
        email = request.POST['email']
        password = request.POST['password']
        print(email, password)


    return render(request, 'login.html')