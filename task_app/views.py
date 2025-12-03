from django.shortcuts import render,redirect,get_object_or_404

# Create your views here.

from django.shortcuts import render

# Create your views here.

from django.views.generic import View,UpdateView

from task_app.forms import TaskForm

from task_app.models import TaskModel

from django.urls import reverse_lazy

from django.db.models import Q


class Add_Task_View(View):

    def get(self,request):

        form=TaskForm

        return render(request,"add_task.html",{"form":form})
    
    def post(self,request):

        print(request.POST)

        form=TaskForm(request.POST)

        if form.is_valid():

            print(form.cleaned_data)

            task=form.save(commit=False)

            task.user=request.user

            task.save()

        return redirect("home")


class TaskListView(View):

    def get(self,request):

        tasks=TaskModel.objects.filter(user=request.user)

        return render(request,"task_list.html",{"tasks":tasks})
    

#class TaskUpdateView(View):

    #def get(self,request,**kwargs):

       # id=kwargs.get("pk")

       # task=TaskModel.objects.get(user=request.user,id=id)

       # form=TaskForm(instance=task)

       # return render(request,"task_update.html",{"form":form})
    
class TaskUpdateView(UpdateView):

    model=TaskModel

    form_class=TaskForm

    template_name="task_update.html"

    success_url=reverse_lazy("home")

    def get_queryset(self):

        return TaskModel.objects.filter(user=self.request.user)
    

class TaskDeleteView(View):

    def get(self,request,**kwargs):

        id=kwargs.get("pk")

        task=get_object_or_404(TaskModel,id=id,user=request.user)

        task.delete()

        return redirect("home")
    

class TaskCompleteView(View):

    def get(self,request,**kwargs):

        id=kwargs.get("pk")

        task=get_object_or_404(TaskModel,id=id,user=request.user)

        task.is_completed=True

        task.save()

        return redirect("home")
    


class TaskSearchView(View):

    template_name="task_search.html"

    def get(self,request):

        query=request.GET.get("q")

       #filtering all expenses of the logined user

        tasks=TaskModel.objects.filter(user=request.user)

        #filtering using the given query from the filtered expense above

        if query:

            tasks = tasks.filter(Q(task_name__icontains=query) | Q(priority__icontains=query))


        return render(request,self.template_name,{"tasks":tasks})


    

