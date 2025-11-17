from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_view, name='home'),
    path('api/create-room/', views.create_room, name='create_room'),
    path('room/<uuid:room_id>/', views.room_view, name='room'),
    path('room/<uuid:room_id>/api/save/', views.save_drawing, name='save_drawing'),
    path('room/<uuid:room_id>/api/drawings/', views.list_drawings, name='list_drawings'),
    path('api/drawings/<int:drawing_id>/', views.load_drawing, name='load_drawing'),
    path('api/drawings/<int:drawing_id>/delete/', views.delete_drawing, name='delete_drawing'),
]

