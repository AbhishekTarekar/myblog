from django.shortcuts import render
from .data import articles
# Create your views here.


 
def home(request):
   
    context = {
        'articles':articles
    }
    return render(request,'home.html',context)




def about(request):
    return render(request, 'about.html')



def artical(request,id):
    data = None
    for artical in articles:
        if artical['id'] == id:
            data = artical
            break

    context = {
        'artical' : data
    }
    return render(request, 'artical-detail.html', context)
    
