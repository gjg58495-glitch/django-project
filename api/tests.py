import json
from django.test import Client, TestCase


class AddEndpointTests(TestCase):
    def setUp(self):
        self.client = Client(enforce_csrf_checks=False)

    def test_add_success(self):
        response = self.client.post(
            '/add/',
            data=json.dumps({'a': 1, 'b': 2}),
            content_type='application/json',
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {'result': 3})

    def test_invalid_method(self):
        response = self.client.get('/add/')
        self.assertEqual(response.status_code, 405)

    def test_missing_values(self):
        response = self.client.post(
            '/add/',
            data=json.dumps({'a': 1}),
            content_type='application/json',
        )
        self.assertEqual(response.status_code, 400)
