import json
from django.test import TestCase
from django.urls import reverse
from .models import Registration


class EventRegistrationTests(TestCase):
    def test_index_page_renders(self):
        response = self.client.get(reverse('index'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'SPORTS DAY !!!')
        self.assertContains(response, 'EVENT REGISTRATION FORM')

    def test_register_event_success(self):
        payload = {
            'name': 'Vijay Anand',
            'reg_no': '212224040012',
            'mobile_no': '9876543210',
            'age': 20,
            'dept': 'CSE',
            'event': 'CRICKET',
        }
        response = self.client.post(
            reverse('register_event'),
            data=json.dumps(payload),
            content_type='application/json',
        )
        self.assertEqual(response.status_code, 201)
        data = response.json()
        self.assertTrue(data['ok'])
        self.assertEqual(Registration.objects.count(), 1)
        self.assertEqual(Registration.objects.first().event, 'CRICKET')

    def test_register_event_validation_error(self):
        payload = {'name': '', 'reg_no': '123', 'mobile_no': '', 'age': 10, 'dept': ''}
        response = self.client.post(
            reverse('register_event'),
            data=json.dumps(payload),
            content_type='application/json',
        )
        self.assertEqual(response.status_code, 400)
        self.assertFalse(response.json()['ok'])
