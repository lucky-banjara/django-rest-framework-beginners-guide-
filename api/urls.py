from django.urls import path
from . import views

# 6 using viewsets
from django.urls import include 
from rest_framework.routers import DefaultRouter 

router = DefaultRouter()
router.register ('employees', views.EmployeeViewset, basename='employee')



urlpatterns = [
    path('students/', views.studentsView),
    path('students/<int:pk>/', views.studentDetailView),

    # path('employees/', views.Employees.as_view()),
    # path('employees/<int:pk>/', views.EmployeeDetail.as_view()),

    # 6 using viewsets
    path('', include(router.urls) ),

    #for blogs
    path('blogs/', views.BlogView.as_view()),
    path('comments/', views.CommentView.as_view()),

    path('blogs/<int:pk>/', views.BlogDetailView.as_view()),
    path('comments/<int:pk>/', views.CommentDetailView.as_view()),

]