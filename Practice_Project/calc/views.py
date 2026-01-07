from django.shortcuts import render
from django.http import HttpResponse
from django.shortcuts import render, redirect
from .models import ImagePost

def home(request):
#     return render(request, "home.html", {'name': 'Vishnu'})

# def add(request):
#     num1 = int(request.POST['num1'])
#     num2 = int(request.POST['num2'])
#     result = num1 + num2
    
#     # Save the new calculation
#     calc = Calculation(num1=num1, num2=num2, result=result)
#     calc.save()
    
#     # Fetch all past calculations
#     calculations = Calculation.objects.all()
    
#     return render(request, "result.html", {'result': result, 'calculations': calculations})

    if request.method == "POST":
        title = request.POST['title']
        image = request.FILES['image']
        
        post = ImagePost(title=title, image=image)
        post.save()
        return redirect('/')

    posts = ImagePost.objects.all()
    return render(request, "home.html", {'name': 'Vishnu', 'posts': posts})

    

