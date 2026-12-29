from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='home'),
    path('about/', views.about, name='about'),
    path('world_sim/', views.world_sim, name='world'),
    path('text_sim/', views.text_sim, name='text'), 
    path('gram/', views.gram, name='gram'),
    path('gram/<int:pk>', views.GramDeletViews.as_view(), name='gram-detail'),
    path('gram-irregunlar/', views.gram_irregunlar, name='gram-irregunlar'),
    path('gram_irregular_t/', views.irregunlar, name='irregunlars')
]
