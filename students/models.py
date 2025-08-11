from django.db import models

class students(models.Model):
    name=models.CharField(max_length=200)
    age=models.IntegerField(default=0)
    
    def __str__(self):
          return self.name
    
class Meta:
        verbose_name = "student"               
        verbose_name_plural = "Student"
        
class Task(models.Model):
    student_reference = models.ForeignKey(
        'students', related_name="all_task" ,
        null=True,
        on_delete=models.CASCADE
    )
    task_name = models.CharField(max_length=200)
    description = models.TextField()

    def __str__(self):
        return self.task_name

class RankSheet(models.Model):
    tamil = models.IntegerField()
    english = models.IntegerField()
    maths = models.IntegerField()
    science = models.IntegerField()
    social_science = models.IntegerField()   
    total = models.IntegerField()
    average = models.FloatField()
    result = models.BooleanField()

    
    