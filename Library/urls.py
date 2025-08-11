

# urls.py
from django.contrib import admin
from django.urls import path, include
from .router import library_router
from .views import*

urlpatterns = [
    # path('admin/', admin.site.urls),
   path("api/", include(library_router.urls)),
   path("laptop/",LaptopView.as_view()),
   path('laptop/<int:pk>/',LaptopViewById.as_view())
]
