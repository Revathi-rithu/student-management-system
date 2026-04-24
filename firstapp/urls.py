from django.urls import path
from .import views
urlpatterns=[
    path('student/',views.display),
    path('insert/',views.insertstudent),
]