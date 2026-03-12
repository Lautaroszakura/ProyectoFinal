from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),

    path('pages/', views.pages_list, name='pages_list'),
    path('pages/<int:pk>/', views.page_detail, name='page_detail'),
    path('pages/create/', views.page_create, name='page_create'),
    path('pages/<int:pk>/update/', views.page_update, name='page_update'),
    path('pages/<int:pk>/delete/', views.page_delete, name='page_delete'),

    path('messages/', views.messages_list, name='messages_list'),
    path('messages/send/', views.send_message, name='send_message'),

    path('signup/', views.signup, name='signup'),
]