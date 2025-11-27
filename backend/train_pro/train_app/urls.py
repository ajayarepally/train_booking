from django.urls import path
from . import views

urlpatterns=[
    path("",view=views.hello,name="home"),
    path("login/",view=views.login_page,name="login_page"),
    path("register/",view=views.register_page,name="register_page"),
    path('reg/',view=views.register,name="reg"),
    path("log/",view=views.log,name="log"),
    path("show/<int:id>/",view=views.show,name="show"),
    
    path("add_upi/",view=views.addupi),
    path("update_upi/<int:id>/",view=views.update),
    path("delete_upi/<int:id>/",view=views.deleteupi),
    path("get_upis/",view=views.getupis)
]