from unittest.mock import Mock, patch

from django.test import SimpleTestCase, TestCase
from django.urls import reverse

from .models import Task
from .utils import get_external_data


class TaskModelTest(TestCase):
    def test_create_task(self):
        task = Task.objects.create(title="Complete Django lecture")
        self.assertEqual(task.title, "Complete Django lecture")
        self.assertFalse(task.completed)

    def test_task_string_representation(self):
        task = Task.objects.create(title="Study testing")
        self.assertEqual(str(task), "Study testing")


class TaskViewTest(TestCase):
    def test_task_list_page(self):
        response = self.client.get(reverse("task_list"))
        self.assertEqual(response.status_code, 200)

    def test_add_task(self):
        response = self.client.post(
            reverse("add_task"),
            {"title": "Learn Django testing"},
        )
        self.assertEqual(response.status_code, 302)
        self.assertTrue(
            Task.objects.filter(title="Learn Django testing").exists()
        )

    def test_toggle_task(self):
        task = Task.objects.create(title="Test toggle")
        response = self.client.get(
            reverse("toggle_task", args=[task.id])
        )
        task.refresh_from_db()
        self.assertTrue(task.completed)
        self.assertEqual(response.status_code, 302)

    def test_delete_task(self):
        task = Task.objects.create(title="Test delete")
        response = self.client.get(
            reverse("delete_task", args=[task.id])
        )
        self.assertFalse(Task.objects.filter(id=task.id).exists())
        self.assertEqual(response.status_code, 302)

    def test_toggle_nonexistent_task(self):
        response = self.client.get(
            reverse("toggle_task", args=[99999])
        )
        self.assertEqual(response.status_code, 404)


class ExternalDataTests(SimpleTestCase):
    @patch("todo.utils.requests.get")
    def test_external_data_success(self, mock_get):
        mock_response = Mock()
        mock_response.json.return_value = {
            "id": 1,
            "title": "Example",
        }
        mock_response.raise_for_status.return_value = None
        mock_get.return_value = mock_response

        result = get_external_data(1)

        self.assertEqual(result["data"]["id"], 1)
        self.assertIsNone(result["error"])
        mock_get.assert_called_once_with(
            "https://jsonplaceholder.typicode.com/posts/1",
            timeout=2,
        )

    @patch("todo.utils.requests.get")
    def test_external_data_timeout(self, mock_get):
        import requests

        mock_get.side_effect = requests.Timeout

        result = get_external_data(1)

        self.assertIsNone(result["data"])
        self.assertEqual(
            result["error"],
            "External service timed out",
        )