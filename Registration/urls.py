from django.urls import path 
from .views import Register_Form,success
urlpatterns=[
    path('register/',Register_Form,name='Register'),
    path('success/',success,name='success')
]