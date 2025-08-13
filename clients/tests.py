from django.test import TestCase
from clients.models import Client
from staff.models import RelationshipManager
from django.contrib.auth import get_user_model
from django.db.utils import IntegrityError

User = get_user_model()


class ClientTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username="jane.doe", password="janeiscool123"
        )
        self.relationship_manager = RelationshipManager.objects.create(
            first_name="Jane", last_name="Doe", user=self.user
        )

    def test_create_client_happy(self):
        client = Client.objects.create(
            first_name="John",
            last_name="Stag",
            relationship_manager=self.relationship_manager,
        )
        self.assertEqual(client.name, "John Stag")
        self.assertEqual(client.active, True)
        self.assertEqual(client.email_address, "example@django.dev")
        self.assertEqual(Client.objects.count(), 1)

    def test_create_client_sad(self):
        with self.assertRaises(IntegrityError) as e:
            Client.objects.create()
        self.assertEqual(
            list(e.exception.args),
            ["NOT NULL constraint failed: clients_client.relationship_manager_id"],
        )
