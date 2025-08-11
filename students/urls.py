from django.contrib import admin
from django.urls import path
from students.views import studentAPI,TaskView,TaskViewById,RankSheetView,task_list_create,task_detail

urlpatterns = [
    # path('admin/', admin.site.urls),
    path('details/',studentAPI.as_view()),
    path('details/<int:student_id>/', studentAPI.as_view()),
    path('task/',TaskView.as_view()),
    path('task/<int:task_id>/',TaskViewById.as_view()),
    
    #function
    path('task/list/create/', task_list_create, name='task-list-create'),
    path('task/update/delete/<int:task_id>/', task_detail, name='task-detail'),
    
    path('rank/',RankSheetView.as_view()),
    path('rank/<int:id>/',RankSheetView.as_view())
    
    
] 