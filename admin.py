from django.contrib import admin

# Register your models here.

from.models import FeedBack
from.models import Contact
from.models import User,LostItem,FoundItem

class FeedBack_Admin(admin.ModelAdmin):
    list_display=["name","email","rating","remark","date"]
class Contact_Admin(admin.ModelAdmin):
    list_display=["name","email","phone","query","date"]
class User_Admin(admin.ModelAdmin):
     list_display=["name","email","phone"]
class LostItem_Admin(admin.ModelAdmin):
     list_display=["item_title","item_category","item_description","last_seein_loaction","lost_date"]
class FoundItem_Admin(admin.ModelAdmin):
      list_display=["item_title","item_category","item_description","found_location","found_date","whatsapp_number"]

admin.site.register(FeedBack)
admin.site.register(Contact)
admin.site.register(User)
admin.site.register(LostItem)
admin.site.register(FoundItem)
admin.site.site_header="Retrieve Me Admin DashBoard"
admin.site.site_title="Found Your Lost Things"
admin.site.index_title="Searching Portal"