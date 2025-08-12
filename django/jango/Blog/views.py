from django.shortcuts import render

posts = [
    {
        'name':"Leshi Oladara",
        'Title':'why you should repent',
        'content':"repent guy",
        'date':'august-9-2025'
    }, {
        'name':"John wick",
        'Title':'live life',
        'content':"live life gee",
        'date':'august-10-2025'
    }
]

def home(request):
    context={
        'posts': posts
    }
    return render(request, "blog/home.html", context)

def about(request):
    return render(request, "blog/about.html",{"title":"about this pagee"})