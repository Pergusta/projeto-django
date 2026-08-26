from django.urls import path
from . import views
urlpatterns = [
 path('', views.Aluno, name='aluno'),
]

urlpatterns = [
    path('', views.listar_alunos, name='listar_alunos'),
    path('novo/', views.criar_aluno, name='criar_aluno'),
    path('<int:pk>/editar/', views.editar_aluno, name='editar_aluno'),
    path('<int:pk>/excluir/', views.excluir_aluno, name='excluir_aluno'),
]