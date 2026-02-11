from django.contrib import admin
from django.urls import path
from courses.views import CourseListCreateView, LevelCreateView
from rest_framework_simplejwt.views import TokenObtainPairView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', TokenObtainPairView.as_view()),
    path('api/courses/', CourseListCreateView.as_view()),
    path('api/levels/', LevelCreateView.as_view()),
]