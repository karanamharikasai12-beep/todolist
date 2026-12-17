from django.test import TestCase
from django.urls import reverse

from tasks.models import Task


class TodoListTests(TestCase):
    def test_add_task_and_description(self):
        response = self.client.post(
            reverse("create_task"),
            {
                "title": "Plan the week",
                "description": "Review priorities",
                "due_date": "2026-12-20",
                "priority": "high",
            },
        )

        self.assertRedirects(response, reverse("todo_list"))
        task = Task.objects.get()
        self.assertEqual(task.title, "Plan the week")
        self.assertEqual(task.description, "Review priorities")
        self.assertEqual(task.due_date.isoformat(), "2026-12-20")
        self.assertEqual(task.priority, Task.Priority.HIGH)
        self.assertFalse(task.completed)

    def test_update_task(self):
        task = Task.objects.create(title="Old title", description="Old note")

        response = self.client.post(
            reverse("update_task", args=[task.pk]),
            {
                "title": "Updated title",
                "description": "Updated note",
                "due_date": "2026-12-21",
                "priority": "low",
            },
        )

        self.assertRedirects(response, reverse("todo_list"))
        task.refresh_from_db()
        self.assertEqual(task.title, "Updated title")
        self.assertEqual(task.description, "Updated note")
        self.assertEqual(task.due_date.isoformat(), "2026-12-21")
        self.assertEqual(task.priority, Task.Priority.LOW)

    def test_toggle_and_delete_task(self):
        task = Task.objects.create(title="Take a break")

        self.client.post(
            reverse("toggle_task", args=[task.pk]),
        )
        task.refresh_from_db()
        self.assertTrue(task.completed)

        self.client.post(
            reverse("delete_task", args=[task.pk]),
        )
        self.assertFalse(Task.objects.filter(pk=task.pk).exists())

    def test_page_renders_empty_state(self):
        response = self.client.get(reverse("todo_list"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Your list is clear")
