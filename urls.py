from django.urls import path,include
from .import views,user_views
urlpatterns = [
     path('',views.home,name="home"),
    path('about_us/',views.about_us,name="about_us"),
    path('contact_us/',views.contact_us,name="contact_us"),
    path('user_login/',user_views.user_login,name="user_login"),
    path('user_reg/',user_views.user_reg,name="user_reg"),
    path('user_feedback/',user_views.user_feedback,name="user_feedback"),
    path('user_home/',user_views.user_home,name="user_home"),
    path('user_logout/',user_views.user_logout,name="user_logout"),
    path('all_feedback/',views.all_feedback,name="all_feedback"),
    path('user_lostitem/',user_views.user_lostitem,name="user_lostitem"),
    path('user_founditem/',user_views.user_founditem,name="user_founditem"),
    path('user_found_product/',user_views.user_found_product,name="user_found_product"),
    path('delete_founditem/<str:id>/',user_views.delete_founditem,name="delete_founditem"),
    path('delete_lostitem/<str:id>/',user_views.delete_lostitem,name="delete_lostitem"),
    path('user_lost_product/',user_views.user_lost_product,name="user_lost_product"),
    path('user_edit_profile/',user_views.user_edit_profile,name="user_edit_profile"),

]