from django.test import TestCase
from django.urls import reverse
from .models import Category, Recipe

class RecipeViewsTest(TestCase):
    def setUp(self):
        self.category = Category.objects.create(name="Test Category")
        for i in range(12):
            Recipe.objects.create(
                title=f"Recipe {i}",
                description="Desc",
                instructions="Instr",
                ingredients="Ingr",
                category=self.category
            )

    def test_main_view(self):
        response = self.client.get(reverse('recipe:main'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'main.html')
        self.assertEqual(len(response.context['recipes']), 10)