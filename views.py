from django.shortcuts import render,HttpResponse,redirect
from.models import Contact,FeedBack
from django.contrib import messages
# Create your views here.

def all_feedback(request):
# #select * from feedback
 feedback_list=FeedBack.objects.all()
 feedback_dict={
    "feedback_key":feedback_list
 }
 return render(request,"retrieve_app/html/all_feedback.html",feedback_dict)
   




def home(request):
    # return HttpResponse("<h1> THIS IS A HOME PAGE")
    return render(request,'retrieve_app/html/index.html')


def about_us(request):
    return render(request,'retrieve_app/html/about_us.html')


def contact_us(request):
    if request.method=="GET":##http protocol method
     return render(request,'retrieve_app/html/contact_us.html')
     
    
    if request.method=="POST":
        user_email=request.POST["email"]#it will read data from the textbox
        user_name=request.POST["name"]
        user_phone=request.POST["phone"]
        user_query=request.POST["query"]
        Contact_obj=Contact(email=user_email,name=user_name,phone=user_phone,query=user_query)
        Contact_obj.save()#it will store data into database table
        messages.success(request,"Thank you for contacting us! We will review your query and response soon.☺️")


        # return render(request, 'retrieve_app/user/user_feedback.html')
        return redirect("contact_us")#logical name of url endpoint
        