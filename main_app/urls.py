from  django.urls import path

from .import views

urlpatterns=[
    path('',views.home),
    path('brand/<int:brand_id>/',views.brand_cars),
    path('car/<int:car_id>/',views.detail_car)
]