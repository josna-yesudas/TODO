from django.shortcuts import render,redirect

from django.views.generic import View

from user_app.forms import UserRegisterForm

from user_app.models import User

from django.contrib.auth import authenticate,login,logout

from task_app.models import TaskModel

# Create your views here.

class UserRegisterView(View):

    def get(self,request):

        forms=UserRegisterForm()

        return render(request,"signup.html",{'form':forms})
    
    def post(self,request):

         username=request.POST.get('username')

         first_name=request.POST.get('first_name')

         last_name=request.POST.get('last_name')

         email=request.POST.get('email')

         password=request.POST.get('password')

         User.objects.create_user(username=username,
                                  first_name=first_name,
                                  last_name=last_name,
                                  email=email,
                                  password=password)
         
         form=UserRegisterForm()

         return redirect("login")
    
class LoginView(View):

        def get(self,request):

            return render(request,'signin.html')
        
        def post(self,request):

            username=request.POST.get('username')

            password=request.POST.get('password')

            user=authenticate(request,username=username,password=password)

            if user:

                login(request,user)

                return redirect("home")
            
            return render(request,'signin.html')
        
class LogoutView(View):
     
     def get(self,request):
          
          logout(request)

          return redirect("home")
    


class BaseView(View):

    def get(self,request):

        if request.user.is_authenticated:
             
              tasks=TaskModel.objects.filter(user=request.user)

              return render(request,"home.html",{"tasks":tasks})
        
        return render(request,"home.html")

             


       
       
           
