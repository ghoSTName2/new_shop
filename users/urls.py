from django.urls import path
from users import views

urlpatterns = [
    path('sing_up/', views.sing_up_user, name='sing_up'),
    path('sing_in/', views.sing_in_user, name='sing_in'),
    path('logut/', views.logut_user, name='logut')
]