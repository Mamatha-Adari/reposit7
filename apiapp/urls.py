
from django.urls import path
from  apiapp import views
urlpatterns = [
   
    path('ulist/',views.ulist,name='ulist'),
     path('weather_view/', views.weather_view, name='weather_view'),
]