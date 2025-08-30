from django.db import models
from django.utils import timezone
# Create your models here.
class FeedBack(models.Model):
    email=models.CharField(max_length=30,primary_key=True)
    name=models.CharField(max_length=55,null=False)
    rating=models.CharField(max_length=5,null=False)
    remark=models.TextField(default="")
    user_pic=models.CharField(max_length=255,default="")
    date=models.DateField(default=timezone.now)

    def _str_(self):#it represent object into string form # self means object
        return self.name

###  Contact Table Model
class Contact(models.Model):
    email=models.CharField(max_length=30)
    name=models.CharField(max_length=55,null=False)
    phone=models.CharField(max_length=13,null=False)
    query=models.TextField(default="")
    date=models.DateField(default=timezone.now)

    def _str_(self):
        return self.name
    
## USER
class User(models.Model):
    name=models.CharField(max_length=60)
    email=models.EmailField(max_length=60,primary_key=True)
    password=models.CharField(max_length=45)
    phone=models.CharField(max_length=13)
    pic_name=models.FileField(upload_to="user_pic/",default="")


    status_type = (
    ('Returned', 'Returned'),
    ('Found', 'Found'),
    ('Lost', 'Lost'),
)


status_type = (
    ('Returned', 'Returned'),
    ('Found', 'Found'),
    ('Lost', 'Lost'),
)

class LostItem(models.Model):
    user=models.ForeignKey(User,on_delete=models.DO_NOTHING)
    item_title=models.CharField(max_length=100,null=False)
    item_category=models.CharField(max_length=50,null=False)
    item_description=models.TextField(default="")
    last_seein_loaction=models.CharField(max_length=255,null=False)
    lost_date=models.CharField(max_length=13,null=False)
    item_status = models.CharField(max_length=20,choices=status_type, default='Lost')
    item_pic=models.FileField(upload_to="item_pic/",default="")
    date=models.DateField(default=timezone.now)


class FoundItem(models.Model):
    user=models.ForeignKey(User,on_delete=models.DO_NOTHING)
    item_title=models.CharField(max_length=100,null=False)
    item_category=models.CharField(max_length=50,null=False)
    item_description=models.TextField(default="")
    found_location=models.CharField(max_length=255,null=False)
    found_date=models.CharField(max_length=13,null=False)
    whatsapp_number=models.CharField(max_length=13,null=False)
    item_status = models.CharField(max_length=20,choices=status_type,default='Found')
    item_pic=models.FileField(upload_to="item_pic/",default="")
    date=models.DateField(default=timezone.now)