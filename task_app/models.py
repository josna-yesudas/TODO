from django.db import models

from user_app.models import User

# Create your models here.

class TaskModel(models.Model):

    priority_choices=[
                      ('High','High'),
                      ('Low','Low')
                      ]
    
    priority=models.CharField(max_length=50,choices=priority_choices)

    task_name=models.CharField(max_length=100)

    user=models.ForeignKey(User,on_delete=models.CASCADE)

    created_date=models.DateTimeField(auto_now_add=True)

    is_completed=models.BooleanField(default=False)
