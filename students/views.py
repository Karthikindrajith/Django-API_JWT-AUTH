# from django.shortcuts import render

# from rest_framework.views import APIView
# from rest_framework.response import Response
# from .models import students

# # class studentAPI(APIView):
# #     def get(self, request):
# #         all_students = students.objects.all()
# #         student_list = []

# #         for s in all_students:
# #             student_dict = {
# #                 "id":s.id,
# #                 "name": s.name,
# #                 "age": s.age
# #             }
# #             student_list.append(student_dict)

# #         return Response(student_list)
        
    
# #     def post(self,request):
# #         print(request.data)
# #         new_student=students(name=request.data['name'],age=request.data['age'])
# #         new_student.save()
# #         return Response("New Students Created ")
    
# #     def patch(self,request,student_id):
# #         print(student_id,"student_id")
# #         student_data=students.objects.filter(id =student_id)
# #         print(student_data)
# #         return Response("data")
# class studentAPI(APIView):
#     def get(self, request, student_id=None):  # accept student_id, default None
#         all_students = students.objects.all()
#         student_list = []

#         for s in all_students:
#             student_dict = {
#                 "id": s.id,
#                 "name": s.name,
#                 "age": s.age
#             }
#             student_list.append(student_dict)

#         return Response(student_list)
        
#     def post(self, request):
#         # print(request.data)
#         new_student = students(name=request.data['name'], age=request.data['age'])
#         new_student.save()
#         return Response("New Students Created ")
    
#     def put(self, request, student_id=None):
#         print(student_id, "student_id")
#         student_data = students.objects.filter(id=student_id)
#         student_data.update(name=request.data['name'], age=request.data['age'])
#         return Response("Student Data Updated")

#     # def delete(self,student_id=None):
#     #     print(student_id,"student_id")
#     #     student_data=students.objects.get(id=student_id)
#     #     student_data.delete()
#     #     return Response("Students Data Deleted ")
    
#     def delete(self, request, student_id=None):
#         print(student_id, "student_id")
#         student_data = students.objects.get(id=student_id)
#         student_data.delete()
#         return Response("Students Data Deleted ")
from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import students,Task,RankSheet
from .serializers import RankSheet_serializer,Task_data_serializer,Task_serializer,students_serializer,students_Task_serializer
from django.shortcuts import get_object_or_404

from rest_framework.permissions import IsAuthenticated

# Function Based View
from rest_framework.decorators import api_view

class studentAPI(APIView):
    permission_classes=[IsAuthenticated]
  
    def get(self, request, student_id=None):
        all_students = students.objects.all()
        # student_list = []

        # for s in all_students:
        #     student_dict = {
        #         "id": s.id,
        #         "name": s.name,
        #         "age": s.age
        #     }
        #     student_list.append(student_dict)

        all_students = students.objects.all()
        student_data = students_Task_serializer(all_students, many=True).data

        return Response(student_data, status=status.HTTP_200_OK)
    def post(self, request):
        new_student = students(name=request.data['name'], age=request.data['age'])
        new_student.save()
        return Response("New Students Created", status=status.HTTP_201_CREATED)
    
    def put(self, request, student_id=None):
        student_data = students.objects.filter(id=student_id)
        student_data.update(name=request.data['name'], age=request.data['age'])
        return Response("Student Data Updated", status=status.HTTP_200_OK)

    def delete(self, request, student_id=None):
        student_data = students.objects.get(id=student_id)
        student_data.delete()
        return Response("Students Data Deleted", status=status.HTTP_204_NO_CONTENT)
    
    
    


class TaskView(APIView):
    def post(self, request):
        new_task = Task_data_serializer(data=request.data)
        if new_task.is_valid():
            new_task.save()
            return Response("New Task Added", status=status.HTTP_201_CREATED)
        else:
            return Response(new_task.errors, status=status.HTTP_400_BAD_REQUEST)
        
    def get(self, request):
        all_task = Task.objects.all()
        task_data = Task_data_serializer(all_task, many=True).data
        return Response(task_data)
    

class TaskViewById(APIView):
    def get(self, request, task_id):
        task = Task.objects.get(id=task_id)
        task_data = Task_serializer(task).data 
        return Response(task_data)
    
    def patch(self, request, task_id):
        task = Task.objects.get(id=task_id)
        update_task = Task_serializer(task, data=request.data, partial=True)
        if update_task.is_valid():
            update_task.save()
            return Response("Task Updated", status=status.HTTP_200_OK)
        else:
            return Response(update_task.errors, status=status.HTTP_400_BAD_REQUEST)
        
    def put(self, request, task_id):
        task = Task.objects.get(id=task_id)
        update_task = Task_serializer(task, data=request.data)  
        if update_task.is_valid():
            update_task.save()
            return Response("Task Updated", status=status.HTTP_200_OK)
        else:
            return Response(update_task.errors, status=status.HTTP_400_BAD_REQUEST)
        
    def delete(self, request, task_id):
        task = Task.objects.get(id=task_id)
        task.delete()
        return Response("Task Deleted", status=status.HTTP_204_NO_CONTENT)

class RankSheetView(APIView):
    def get(self,request,id=None):
        if id==None:
            all_rank=RankSheet.objects.all()
            rank_data=RankSheet_serializer(all_rank,many=True).data
            return Response(rank_data)
        else:
            rank=RankSheet.objects.get(id=id)
            rank_data=RankSheet_serializer(rank).data
            return Response(rank_data)  
    
    
    
    def post(self, request):
        # Calculate total marks
        Total_marks = (
            request.data['tamil']
            + request.data['english']
            + request.data['maths']
            + request.data['science']
            + request.data['social_science']
        )

        # Calculate average
        average_marks = Total_marks / 500

        # Check pass/fail
        if (request.data["tamil"] >= 35) and (request.data["english"] >= 35) and \
           (request.data["maths"] >= 35) and (request.data["science"] >= 35) and \
           (request.data["social_science"] >= 35):
            student_result = True
        else:
            student_result = False

        # Save to DB (field names must match model exactly)
        new_data = RankSheet.objects.create(
            tamil=request.data['tamil'],
            english=request.data['english'],
            maths=request.data['maths'],
            science=request.data['science'],
            social_science=request.data['social_science'],
            total=Total_marks,
            average=average_marks,
            result=student_result
        )  
        new_data.save()
        return Response("Rank Sheet Created", status=status.HTTP_201_CREATED)
    
    def patch(self, request, id):
        rank = get_object_or_404(RankSheet, id=id)
        serializer = RankSheet_serializer(rank, data=request.data, partial=True)  # partial update
        if serializer.is_valid():
            serializer.save()
            return Response(
            {
                "message": "Rank Sheet Updated Successfully",
                "data": serializer.data
            },
            status=status.HTTP_200_OK
        )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    
    def delete(self, request, id):
        rank = get_object_or_404(RankSheet, id=id)
        rank.delete()
        return Response({"message": "Rank sheet deleted successfully"}, status=status.HTTP_204_NO_CONTENT)

# Create & List Tasks
@api_view(['GET', 'POST'])
def task_list_create(request):
    if request.method == 'GET':
        all_task = Task.objects.all()
        task_data = Task_serializer(all_task, many=True)
        return Response(task_data.data)

    elif request.method == 'POST':
        new_task = Task_serializer(data=request.data)
        if new_task.is_valid():
            new_task.save()
            return Response("New Task Added", status=status.HTTP_201_CREATED)
        return Response(new_task.errors, status=status.HTTP_400_BAD_REQUEST)



@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
def task_detail(request, task_id):
    try:
        task = Task.objects.get(id=task_id)
    except Task.DoesNotExist:
        return Response({"error": "Task not found"}, status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        task_data = Task_serializer(task)
        return Response(task_data.data)

    elif request.method == 'PATCH':
        update_task = Task_serializer(task, data=request.data, partial=True)
        if update_task.is_valid():
            update_task.save()
            return Response("Task Updated", status=status.HTTP_200_OK)
        return Response(update_task.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == 'PUT':
        update_task = Task_serializer(task, data=request.data)
        if update_task.is_valid():
            update_task.save()
            return Response("Task Updated", status=status.HTTP_200_OK)
        return Response(update_task.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == 'DELETE':
        task.delete()
        return Response("Task Deleted", status=status.HTTP_204_NO_CONTENT)