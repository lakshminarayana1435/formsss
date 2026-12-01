from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
from app.models import *

def create_webpage(request):
    if request.method=='POST':
        tn=request.POST['topic']
        na=request.POST['name']
        ul=request.POST['ul']
        t=Topic.objects.get_or_create(topic_name=tn)[0]
        t.save()
        w=Webpage.objects.get_or_create(topic_name=t,name=na,url=ul)[0]
        w.save()
        return HttpResponse('Webpage is inserterd')
    return render(request,'create_webpage.html')