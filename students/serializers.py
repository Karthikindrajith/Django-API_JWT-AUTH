from rest_framework.serializers import ModelSerializer
from .models import Task,RankSheet,students

class students_serializer(ModelSerializer):
    class Meta:
        model=students
        fields="__all__"
        
        
class Task_serializer(ModelSerializer):
    class Meta:
        model=Task
        fields='__all__'



class students_Task_serializer(ModelSerializer):
    
    all_task=Task_serializer(many=True)
    class Meta:
        model=students
        fields="__all__"
        
class Task_data_serializer(ModelSerializer):
 
    student_reference =students_serializer()
    class Meta:
        model=Task
        fields='__all__'
        
class RankSheet_serializer(ModelSerializer):
    class Meta:
        model=RankSheet
        fields="__all__"