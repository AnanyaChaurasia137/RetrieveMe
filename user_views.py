from django.shortcuts import render,HttpResponse,redirect
from .models import FeedBack,User,LostItem,FoundItem
from django.contrib import messages


def user_edit_profile(request):
      if request.method=='GET':
            user_email=request.session["user_key"]
            user_obj=User.objects.get(email=user_email)
            user_dict={"user_info":user_obj}

            return render(request,'retrieve_app/user/user_edit_profile.html',user_dict)
      if request.method=='POST':
            profile_pic=request.FILES.get("pic")
            user_phone=request.POST["phone"]
            user_name=request.POST["name"]
            user_email=request.session["user_key"]
            user_obj=User.objects.get(email=user_email)
            if profile_pic is not None:
              user_obj.pic_name=profile_pic

            user_obj.name=user_name
            user_obj.phone=user_phone
            user_obj.save()
            messages.success(request,"Profile Updated Successfully")
            return redirect("user_home")

def delete_lostitem(request,id):
     item=LostItem.objects.get(id=id)
     item.item_status="received"
     item.delete()
     return  redirect("user_lost_product")

def user_lost_product(request):
      if request.method=="GET":   
       user_lostitem_list=LostItem.objects.all()
       LostItem_dict={"lostitem_key":user_lostitem_list}
       return render(request,'retrieve_app/user/user_lost_product.html',LostItem_dict)
      if request.method=="POST":
           item_category=request.POST["item_category"]
           item_title=request.POST["item_title"]
      if item_title!="":
            product=LostItem.objects.filter(item_title__icontains=item_title)
      if item_category!="":
            product=LostItem.objects.filter(item_category=item_category)
            product_dict={
                 "lostitem_key":product
            }
           
            return render(request, 'retrieve_app/user/user_lost_product.html',product_dict)



def delete_founditem(request,id):
     item=FoundItem.objects.get(id=id)
     item.item_status="received"
     item.delete()
     return  redirect("user_found_product")



def user_found_product(request):
      if request.method=="GET":   
       user_founditem_list=FoundItem.objects.all()
       founditem_dict={"founditem_key":user_founditem_list}
       return render(request,'retrieve_app/user/user_found_product.html',founditem_dict)
      if request.method=="POST":
           item_category=request.POST["item_category"]
           item_title=request.POST["item_title"]
      if item_title!="":
            product=FoundItem.objects.filter(item_title__icontains=item_title)
      if item_category!="":
            product=FoundItem.objects.filter(item_category=item_category)
            product_dict={
                 "founditem_key":product
            }
           
            return render(request, 'retrieve_app/user/user_found_product.html',product_dict)


def user_founditem(request):
      if request.method=='GET':
          return render(request, 'retrieve_app/user/user_founditem.html')
      if request.method=="POST":
           item_title=request.POST["item_title"]
           item_category=request.POST["item_category"]
           item_description=request.POST["item_description"]
           found_location=request.POST["found_location"]
           found_date=request.POST["found_date"]
           item_pic=request.FILES["item_pic"]
           whatsapp_number=request.POST["number"]
           email=request.session["user_key"]
           user_obj=User.objects.get(email=email)
           founditem_obj=FoundItem(user=user_obj,item_title=item_title,item_category=item_category,item_description=item_description,found_location=found_location,found_date=found_date,item_pic=item_pic)
           print(item_title,item_category,item_description,found_location,found_date,item_pic,whatsapp_number)
           messages.success(request,"YOUR ITEM HAS BEEN FOUND, KINDLY VISIT THE RETRIEVE ME OFFICE TO COLLECT IT. PLEASE BRING YOUR ID FOR VEIFICATION, THANK YOU.  ")
           founditem_obj.save()
          
           return render(request,"retrieve_app/user/user_founditem.html")


def user_lostitem(request):
      if request.method=='GET':
          return render(request, 'retrieve_app/user/user_lostitem.html')
      if request.method=="POST":
           item_title=request.POST["item_title"]
           item_category=request.POST["item_category"]
           item_description=request.POST["item_description"]
           last_seein_location=request.POST["last_seein_location"]
           lost_date=request.POST["lost_date"]
           item_pic=request.FILES["item_pic"]
           email=request.session["user_key"]
           user_obj=User.objects.get(email=email)
           lostitem_obj=LostItem(user=user_obj,item_title=item_title,item_category=item_category,item_description=item_description,last_seein_loaction=last_seein_location,lost_date=lost_date,item_pic=item_pic)
           print(item_title,item_category,item_description,last_seein_location,lost_date,item_pic)
           messages.success(request,"We receive your message , after sometime we will contact you!")
           lostitem_obj.save()
          
           return render(request,"retrieve_app/user/user_lostitem.html")

           


def user_logout(request):
     
     request.session.flush()# it will kill the session
     messages.success(request,"SUCCESSFULLY LOGGED OUT ,THANK YOU")
     return redirect("user_login")


def user_login(request):
    if request.method=='GET':##http protocol method 
          return render(request, 'retrieve_app/user/user_login.html')
    if request.method=="POST":
         
      user_email=request.POST["email"]
      user_pass=request.POST["password"]
      user_list=User.objects.filter(email=user_email,password=user_pass)
      if len(user_list)>0:
               
            

            # user_object=user_list[0]
            request.session["user_key"]=user_email
            # request.session["user_rol"]="user"
            return redirect("user_home")
      


      else:

            
            messages.error(request,"INVALID CREDENTIAL⚡")
            return redirect('user_login')

      


def user_reg(request):
        if request.method=='GET':##http protocol method
          
          return render(request, 'retrieve_app/user/user_reg.html')
        

        if request.method=="POST":
             user_name=request.POST["name"]#it will read data from the textbox
             user_email=request.POST["email"]
             user_phone=request.POST["phone"]
             user_password=request.POST["password"]
             user_pic=request.FILES.get("profile_pic")
             user_obj=User(name=user_name,email=user_email,password=user_password,phone=user_phone,pic_name=user_pic)
             user_obj.save()
             return redirect("user_login")



def user_feedback(request):
    if request.method=='GET':##http protocol method
           user_email= request.session['user_key']
           user_obj=User.objects.get(email=user_email)
           user_dict={"user_detail":user_obj}
           

           return render(request, 'retrieve_app/user/user_feedback.html',user_dict)
    
    if request.method=="POST":
            user_name=request.POST["name"]#it will read data from the textbox
            user_email=request.POST["email"]
            user_rating=request.POST["rating"]
            user_remark=request.POST["remark"]
            user_pic=request.POST["pic_path"]
            FeedBack_obj=FeedBack(email=user_email,name=user_name,rating=user_rating,remark=user_remark,user_pic=user_pic)
            FeedBack_obj.save()#it will store data into database table
            messages.success(request,"Thank you for sharing your thoughts with us-your feedback helps us improve.🙏")

            # return render(request, 'retrieve_app/user/user_feedback.html')
            return redirect("user_feedback")#logical name of your URL endpoint  

def user_home(request):
         if request.method=='GET':
           
           ##fetch/get the value from session
           user_email=request.session["user_key"]
           user_obj=User.objects.get(email=user_email)
           #select* from User where email=user_email

           ##sending object from views to template
           ## create a dict and bind object with a key 
           ## then send the dictionary
           user_dict={"user_info":user_obj}
           

           return render(request, 'retrieve_app/user/user_home.html',user_dict) 