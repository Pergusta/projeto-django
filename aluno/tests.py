from django.test import TestCase
from django.urls import reverse

from .models import Aluno


class AlunoCRUDTests(TestCase):

    def setUp(self):
        self.aluno = Aluno.objects.create(
            nome='João',
            curso='Engenharia',
            bio='Aluno de teste'
        )

    def test_listar_alunos_get(self):
        response = self.client.get(reverse('listar_alunos'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'João')
        self.assertTemplateUsed(response, 'aluno/aluno.html')

    def test_criar_aluno_get(self):
        response = self.client.get(reverse('criar_aluno'))

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'aluno/form_aluno.html')

    def test_criar_aluno_post(self):
        response = self.client.post(
            reverse('criar_aluno'),
            {
                'nome': 'Maria',
                'curso': 'Sistemas de Informação',
                'bio': 'Nova aluna'
            }
        )

        self.assertRedirects(response, reverse('listar_alunos'))

        self.assertTrue(
            Aluno.objects.filter(nome='Maria').exists()
        )

    def test_editar_aluno_get(self):
        response = self.client.get(
            reverse('editar_aluno', args=[self.aluno.pk])
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'João')
        self.assertTemplateUsed(response, 'aluno/form_aluno.html')

    def test_editar_aluno_post(self):
        response = self.client.post(
            reverse('editar_aluno', args=[self.aluno.pk]),
            {
                'nome': 'João Atualizado',
                'curso': 'Ciência da Computação',
                'bio': 'Bio atualizada'
            }
        )

        self.assertRedirects(response, reverse('listar_alunos'))

        self.aluno.refresh_from_db()

        self.assertEqual(self.aluno.nome, 'João Atualizado')
        self.assertEqual(
            self.aluno.curso,
            'Ciência da Computação'
        )

    def test_excluir_aluno_get(self):
        response = self.client.get(
            reverse('excluir_aluno', args=[self.aluno.pk])
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'João')
        self.assertTemplateUsed(
            response,
            'aluno/confirmar_exclusao.html'
        )

        self.assertTrue(
            Aluno.objects.filter(pk=self.aluno.pk).exists()
        )

    def test_excluir_aluno_post(self):
        response = self.client.post(
            reverse('excluir_aluno', args=[self.aluno.pk])
        )

        self.assertRedirects(response, reverse('listar_alunos'))

        self.assertFalse(
            Aluno.objects.filter(pk=self.aluno.pk).exists()
        )