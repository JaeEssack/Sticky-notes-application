from django.test import TestCase
from django.urls import reverse
from .models import Note


class NoteModelTest(TestCase):

    def setUp(self):
        self.note = Note.objects.create(
            title="Test Note",
            content="This is the content of the test note."
        )

    def test_note_creation(self):
        self.assertEqual(self.note.title, "Test Note")
        self.assertEqual(self.note.content, "This is the content of the test note.")
        self.assertTrue(isinstance(self.note, Note))

    def test_note_str_representation(self):
        self.assertEqual(str(self.note), "Test Note")


class NoteViewTest(TestCase):
    def setUp(self):
        self.note1 = Note.objects.create(title="First Note", content="Content for the first note.")
        self.note2 = Note.objects.create(title="Second Note", content="Content for the second note.")

    def test_note_list_view(self):
        response = self.client.get(reverse('note_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "First Note")
        self.assertContains(response, "Second Note")
        self.assertTemplateUsed(response, 'notes/note_list.html')
        self.assertEqual(len(response.context['notes']), 2)

    def test_create_note_view(self):
        url = reverse('note_create')
        data = {
            'title': 'New Note from Test',
            'content': 'This note was created via a test POST request.'
        }
        response = self.client.post(url, data, follow=True)
        self.assertEqual(Note.objects.count(), 3)
        self.assertContains(response, "New Note from Test")

    def test_update_note_view(self):
        url = reverse('note_update', args=[self.note1.pk])
        data = {
            'title': 'Updated First Note',
            'content': 'Content has been updated.'
        }
        response = self.client.post(url, data, follow=True)

        updated_note = Note.objects.get(pk=self.note1.pk)

        self.assertEqual(updated_note.title, 'Updated First Note')
        self.assertEqual(updated_note.content, 'Content has been updated.')
        self.assertContains(response, "Updated First Note")
        
    def test_invalid_create_note_view(self):
        url = reverse('note_create')
        data = {
            'title': '',
            'content': 'This note should not be created.'
        }
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Note.objects.count(), 2)

