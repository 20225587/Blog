from django.shortcuts import render

# Create your views here.
def base(request):
    return render(request, 'base.html')
def index(request):
    return render(request, 'index.html')
def about(request):
    return render(request, 'about.html')
def contact(request):
    return render(request, 'contact.html')
def category(request):
    return render(request, 'category.html')
def post(request):
    return render(request, 'post.html')
def page(request):
    return render(request, 'page.html')