from django.shortcuts import render
from django.http import HttpResponse,JsonResponse
from .models import usermodel,upimodel,adminmodel
from .serializers import userserializer,upiserializer,adminserializer
from django.views.decorators.csrf import csrf_exempt
import json
from trains.models import Trains

# Create your views here.
def hello(req):
    traindata=Trains.objects.all()
    return render(req,"train_app/home.html",{"train":traindata})

def login_page(req):
    return render(req,"train_app/login.html")

def register_page(req):
    return render(req,"train_app/register.html")

@csrf_exempt
def show(req,id):
    data=usermodel.objects.get(id=id)
    return render(req,"train_app/profile.html",{"user":data})


@csrf_exempt
def register(req):
    if req.method=="POST":
        data=json.loads(req.body)
        # data=req.POST.dict()
        if data["role"]=="user":
            serialized= userserializer(data=data)
            if serialized.is_valid():
                serialized.save()
                return JsonResponse({"msg":serialized.data})
                # return render(req,"train_app/login.html")
            else:
                # return render(req,"train_app/register.html")
                return HttpResponse("not regiatered")
        elif data["role"]=="admin":
            if data["key"]=="9999":
                serialized= adminserializer(data=data)
                if serialized.is_valid():
                    serialized.save()
                    return JsonResponse({"msg":serialized.data})
                else:
                    return HttpResponse("not registered")

@csrf_exempt
def log(req):
    if req.method=="POST":
            # data=req.POST.dict()
            data=json.loads(req.body)
            username=data["username"]
            password=data["password"]
            role=data["role"]
            
            if role=="admin":
                admin1=adminmodel.objects.get(username=username,password=password,role=role)
                if admin1:
                    return JsonResponse({"msg":admin1})
            elif role=="user":
                user=usermodel.objects.get(username=username,password=password,role=role)
                if user:
                    return JsonResponse({"msg":user})
                    # return render(req,"train_app/dashboard.html",{"user":user,"train":traindata})
                else:
                    # return render(req,"train_app/login.html",{"error":"Invalid credentials"})
                    return HttpResponse("invalid")


####Upi

@csrf_exempt
def addupi(req):
    if req.method=="POST":
        data=json.loads(req.body)
        serializeddata=upiserializer(data=data)
        if serializeddata.is_valid():
            serializeddata.save()
            return HttpResponse("success")
        else:
            return HttpResponse("no")

@csrf_exempt
def getupis(req):
    data=list(upimodel.objects.values())
    return JsonResponse({"all":data})

@csrf_exempt
def deleteupi(req,id):
    if req.method=="DELETE":
        data=upimodel.objects.get(id=id)
        data.delete()
        return HttpResponse("Deleted")
    else:
        return HttpResponse("check method")

@csrf_exempt
def update(req,id):
    if req.method=="PUT":
        data=json.loads(req.body)
        db_data=upimodel.objects.get(id=id)
        ser=upiserializer(db_data,data)
        if ser.is_valid():
            ser.save()
            return HttpResponse("success")
        else:
            return HttpResponse("no update")
