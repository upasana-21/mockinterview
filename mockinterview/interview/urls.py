from django.urls import path
from .views import *


urlpatterns = [
    path('', homepage, name='homepage'),
    path('register/', register, name='register'),
    path('interview/<int:candidate_id>/', interview, name='interview'),
    path('result/<int:candidate_id>/', result, name='result'),
]
