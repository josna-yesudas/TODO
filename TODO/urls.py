"""
URL configuration for TODO project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from user_app.views import *
from task_app.views import *

urlpatterns = [
    path('admin/', admin.site.urls),
    path('signup/',UserRegisterView.as_view(),name="signup"),
    path('signin/',LoginView.as_view(),name="login"),
    path('logout/',LogoutView.as_view(),name="logout"),
    path('add_task/',Add_Task_View.as_view(),name="add_task"),
    path('task_list/',TaskListView.as_view()),
    path('task_update/<int:pk>',TaskUpdateView.as_view(),name="task_update"),
    path("",BaseView.as_view(),name="home"),
    path('task_delete/<int:pk>',TaskDeleteView.as_view(),name="task_delete"),
    path('task_complete/<int:pk>',TaskCompleteView.as_view(),name="complete"),
    path('search/',TaskSearchView.as_view(),name="task_search")

]
