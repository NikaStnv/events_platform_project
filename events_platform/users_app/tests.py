from django.test import TestCase
from users_app.models import CustomUsers
from users_app.views import UserViewSet


#======================= TESTS FOR users_app/models.py and users_app/views.py =========================

class CustomUsersTestCase(TestCase):
    def setUp(self):
        # Створення тестового користувача
        self.user = CustomUsers.objects.create_user(first_name="Test", last_name="User", email="test_user@email.com", password="testpassword123")

    def test_user_creation(self):
        self.assertEqual(self.user.email, "test_user@email.com")
        self.assertTrue(self.user.check_password("testpassword123"))
        self.assertEqual(self.user.first_name, "Test")
        self.assertEqual(self.user.last_name, "User")
        self.assertTrue(self.user.is_active)
        self.assertFalse(self.user.is_staff)    
        self.assertFalse(self.user.is_superuser)
        self.assertEqual(self.user.user_type, 'CLIENT')  
        self.assertIsNone(self.user.date_of_birth)
        self.assertEqual(self.user.phone, "")
    
    def test_user_str(self):
        self.assertEqual(str(self.user), "Test User")
    
    def test_get_full_name(self):
        self.assertEqual(self.user.get_full_name(), "Test User")
    
    def test_get_short_name(self):
        self.assertEqual(self.user.get_short_name(), "Test")
    
    def test_user_permissions(self):
        self.assertTrue(self.user.has_perm('users_app.view_customusers'))
        self.assertFalse(self.user.has_perm('users_app.delete_customusers'))
    
    def test_superuser_creation(self):
        superuser = CustomUsers.objects.create_superuser(email="super_user@email.com", password="superpassword123")
        self.assertTrue(superuser.is_staff) 
        self.assertTrue(superuser.is_superuser)
        self.assertTrue(superuser.is_active)
        self.assertEqual(superuser.user_type, 'SUPERUSER')
        self.assertEqual(str(superuser), "super_user@email.com")
        self.assertTrue(superuser.has_perm('users_app.delete_customusers'))

    def test_create_user_without_email(self):
        with self.assertRaises(ValueError):
            CustomUsers.objects.create_user(first_name="NoEmail", last_name="User", email="", password="noemailpassword")



#======================= TESTS FOR users_app/views.py =========================

class UserViewSetTestCase(TestCase):
    def setUp(self):
        # Створення користувачів різних типів
        self.client_user = CustomUsers.objects.create_user(first_name="Client", last_name="User", email="client@mail.com", password="clientpass")
        self.speaker_user = CustomUsers.objects.create_user(first_name="Speaker", last_name="User", email="speaker@mail.com", password="speakerpass", user_type='SPEAKER')
        self.organizer_user = CustomUsers.objects.create_user(first_name="Organizer", last_name="User", email="organiser@mail.com", password="organizerpass", user_type='ORGANIZER')
        self.moderator_user = CustomUsers.objects.create_user(first_name="Moderator", last_name="User", email="moderator@mail.com", password="moderatorpass", user_type='MODERATOR')
        self.admin_user = CustomUsers.objects.create_user(first_name="Admin", last_name="User", email="admin@mail.com", password="adminpass", user_type='ADMIN', is_staff=True)
        self.superuser = CustomUsers.objects.create_superuser(email="super_user@mail.com", password="superpass")
        self.viewset = UserViewSet()

    def test_get_queryset_anonymous(self):
        self.viewset.request = type('Request', (object,), {'user': type('User', (object,), {'is_authenticated': False})()})() # Анонімний користувач
        queryset = self.viewset.get_queryset()
        self.assertEqual(queryset.count(), 0)
    
    def test_get_queryset_client(self):
        self.viewset.request = type('Request', (object,), {'user': self.client_user})()
        queryset = self.viewset.get_queryset()
        self.assertEqual(queryset.count(), 1)
        self.assertEqual(queryset.first(), self.client_user) # Перевірка, що клієнт бачить тільки себе
    
    def test_get_queryset_speaker(self):
        self.viewset.request = type('Request', (object,), {'user': self.speaker_user})()
        queryset = self.viewset.get_queryset()
        self.assertEqual(queryset.count(), 1)
        self.assertEqual(queryset.first(), self.speaker_user)
    
    def test_get_queryset_organizer(self):
        self.viewset.request = type('Request', (object,), {'user': self.organizer_user})()
        queryset = self.viewset.get_queryset()
        self.assertIn(self.organizer_user, queryset) # Перевірка, що організатор бачить себе
        self.assertTrue(queryset.filter(speaker__isnull=False).exists()) # Перевірка, що організатор бачить спікерів
        self.assertTrue(queryset.filter(registrations__event__organizer__user=self.organizer_user).exists()) # Перевірка, що організатор бачить користувачів, зареєстрованих на його події
        self.assertGreaterEqual(queryset.count(), 1) # Перевірка, що є принаймні один користувач (себе самого)

    def test_get_queryset_moderator(self):
        self.viewset.request = type('Request', (object,), {'user': self.moderator_user})()
        queryset = self.viewset.get_queryset()
        self.assertTrue(queryset.filter(is_active=True).exists()) # Перевірка, що всі активні користувачі присутні
        self.assertGreaterEqual(queryset.count(), 1) # Перевірка, що є принаймні один користувач

    def test_get_queryset_admin(self):
        self.viewset.request = type('Request', (object,), {'user': self.admin_user})()
        queryset = self.viewset.get_queryset()
        self.assertGreaterEqual(queryset.count(), 1)
        self.assertEqual(queryset.count(), CustomUsers.objects.count()) # Перевірка, що всі користувачі присутні
        self.assertIn(self.client_user, queryset)
        self.assertIn(self.speaker_user, queryset)
        self.assertIn(self.organizer_user, queryset)  
        self.assertIn(self.moderator_user, queryset)
        self.assertIn(self.admin_user, queryset)
        self.assertIn(self.superuser, queryset)

    def test_get_queryset_superuser(self):
        self.viewset.request = type('Request', (object,), {'user': self.superuser})()  
        queryset = self.viewset.get_queryset()  
        self.assertGreaterEqual(queryset.count(), 1)  
        self.assertIn(self.client_user, queryset) # Перевірка, що всі користувачі присутні
        self.assertIn(self.speaker_user, queryset)
        self.assertIn(self.organizer_user, queryset)
        self.assertIn(self.moderator_user, queryset)
        self.assertIn(self.admin_user, queryset)
        self.assertIn(self.superuser, queryset) 
    
    def test_get_permissions_anonymous(self):
        self.viewset.action = 'list'
        self.viewset.request = type('Request', (object,), {'user': type('User', (object,), {'is_authenticated': False})()})()
        permissions = self.viewset.get_permissions()
        self.assertTrue(any(isinstance(p, permissions.IsAuthenticated) for p in permissions) == False)  # Анонімам нічого не дозволено

    def test_get_permissions_authenticated(self):
        self.viewset.action = 'list'
        self.viewset.request = type('Request', (object,), {'user': self.client_user})()
        permissions = self.viewset.get_permissions()
        self.assertTrue(any(isinstance(p, permissions.IsAuthenticated) for p in permissions)) # Авторизованим дозволено читати

    def test_get_permissions_create(self):
        self.viewset.action = 'create'
        self.viewset.request = type('Request', (object,), {'user': type('User', (object,), {'is_authenticated': False})()})()
        permissions = self.viewset.get_permissions()
        self.assertTrue(any(isinstance(p, permissions.AllowAny) for p in permissions))  # Створення користувачів дозволено всім

    def test_get_permissions_update_delete(self):
        self.viewset.action = 'update'
        self.viewset.request = type('Request', (object,), {'user': self.admin_user})()
        permissions = self.viewset.get_permissions()
        self.assertTrue(any(isinstance(p, permissions.IsAdminUser) for p in permissions))  # Зміна і видалення дозволено тільки адміністраторам
        self.viewset.action = 'destroy'
        permissions = self.viewset.get_permissions()
        self.assertTrue(any(isinstance(p, permissions.IsAdminUser) for p in permissions))

    def test_get_permissions_non_admin_update_delete(self):
        self.viewset.action = 'update'
        self.viewset.request = type('Request', (object,), {'user': self.client_user})()
        permissions = self.viewset.get_permissions()
        self.assertFalse(any(isinstance(p, permissions.IsAdminUser) for p in permissions))  # Зміна і видалення не дозволено не адміністраторам
        self.viewset.action = 'destroy'
        permissions = self.viewset.get_permissions()
        self.assertFalse(any(isinstance(p, permissions.IsAdminUser) for p in permissions))
        self.assertTrue(any(isinstance(p, permissions.IsAuthenticated) for p in permissions))   # Але має бути авторизованим
    






