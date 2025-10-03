from django.db import models
from django.utils.translation import gettext_lazy as _

# ==================== TEXTCHOICES (для полів моделей) ====================
class UserType(models.TextChoices):
    CLIENT = 'CLIENT', _('Клієнт')
    ORGANIZER = 'ORGANIZER', _('Організатор')
    MODERATOR = 'MODERATOR', _('Модератор')
    SPEAKER = 'SPEAKER', _('Спікер')
    ADMIN = 'ADMIN', _('Адміністратор')
    SUPERUSER = 'SUPERUSER', _('Суперкористувач')
    
class EventType(models.TextChoices):
    CONFERENCE = 'CONFERENCE', 'Конференція'
    SEMINAR = 'SEMINAR', 'Семінар'
    WORKSHOP = 'WORKSHOP', 'Воркшоп'
    MEETUP = 'MEETUP', 'Зустріч'
    LECTURE = 'LECTURE', 'Лекція'
    NETWORKING = 'NETWORKING', 'Нетворкінг'

class EventStatus(models.TextChoices):
    DRAFT = 'DRAFT', _('Чернетка')
    PUBLISHED = 'PUBLISHED', _('Опубліковано')
    CANCELLED = 'CANCELLED', _('Скасовано')
    ARCHIVED = 'ARCHIVED', _('В архіві')

class RegistrationStatus(models.TextChoices):
    CONFIRMED = 'CONFIRMED', _('Підтверджено')
    WAITING_LIST = 'WAITING_LIST', _('Лист очікування')
    CANCELLED = 'CANCELLED', _('Скасовано')

# ==================== ПОВІДОМЛЕННЯ (MESSAGES) ====================
class SuccessMessages:
    REGISTRATION_SUCCESS = _("Реєстрація успішна! Перевірте вашу пошту.")
    EVENT_CREATED = _("Подію успішно створено.")
    PROFILE_UPDATED = _("Профіль успішно оновлено.")
    TICKET_SENT = _("Квиток успішно відправлено на email.")

class ErrorMessages:
    EVENT_FULL = _("На жаль, вільних місць не залишилось.")
    REGISTRATION_CLOSED = _("Реєстрація на цю подію вже закрита.")
    PERMISSION_DENIED = _("У вас немає дозволу для цієї дії.")
    USER_EXISTS = _("Користувач з таким email вже існує.")
    REQUERED_EMAIL = _("Email є обов'язковим полем.")
   
class ValidationErrors:
    TITLE_TOO_SHORT = _("Назва повинна містити щонайменше 5 символів.")
    INVALID_EMAIL = _("Будь ласка, введіть коректний email адрес.")
    FUTURE_DATE_REQUIRED = _("Дата повинна бути у майбутньому.")
    SUPERUSER_STATUS = _("Суперкористувач повинен мати статус is_superuser=True та is_staff=True.")
    USER_EMAIL_EXIST = _("Користувач з таким email вже існує")
    UNCORRECT_EMAIL_OR_PASSWORD = _("Некоректний email або пароль")
    USER_NOT_ACTIVE = _("Обліковий запис не активний")
    NEED_EMAIL_AND_PASSWORD = _("Необхідно ввести email та пароль")


    

# ==================== ПОМИЛКИ (ERROR CODES) ====================
class ErrorCodes:
    VALIDATION_ERROR = "validation_error"
    PERMISSION_DENIED = "permission_denied"
    NOT_FOUND = "not_found"
    EVENT_FULL = "event_full"
    REGISTRATION_CLOSED = "registration_closed"

# ==================== ДОЗВОЛИ (PERMISSIONS) ====================
class Permissions:
    # Дозволи для подій
    EVENT_CREATE = "events.add_event"
    EVENT_EDIT = "events.change_event"
    EVENT_DELETE = "events.delete_event"
    EVENT_VIEW_ALL = "events.view_all_events"
    
    # Дозволи для користувачів
    USER_MANAGE = "accounts.manage_users"
    USER_VIEW_ALL = "accounts.view_all_users"
    
    # Дозволи для реєстрацій
    REGISTRATION_APPROVE = "registrations.approve_registration"
    REGISTRATION_VIEW_ALL = "registrations.view_all_registrations"

# ==================== КЛАСИ ДЛЯ URL ТА ШЛЯХІВ ====================
class UrlNames:
    """Імена URL-шляхів для використання в reverse()"""
    EVENT_LIST = "event_list"
    EVENT_DETAIL = "event_detail"
    EVENT_CREATE = "event_create"
    EVENT_UPDATE = "event_update"
    EVENT_DELETE = "event_delete"
    
    REGISTRATION_CREATE = "registration_create"
    REGISTRATION_LIST = "registration_list"
    
    USER_PROFILE = "user_profile"
    USER_DASHBOARD = "user_dashboard"
    
    LOGIN = "login"
    LOGOUT = "logout"
    REGISTER = "register"

class UrlPatterns:
    """Самі URL-шляхи (для urls.py)"""
    EVENT_LIST = "events/"
    EVENT_DETAIL = "events/<int:pk>/"
    EVENT_CREATE = "events/create/"
    EVENT_UPDATE = "events/<int:pk>/update/"
    EVENT_DELETE = "events/<int:pk>/delete/"
    
    REGISTRATION_CREATE = "events/<int:event_id>/register/"
    REGISTRATION_LIST = "my-registrations/"
    
    USER_PROFILE = "profile/"
    USER_DASHBOARD = "dashboard/"

    # LOGIN = "login/"
    # LOGOUT = "logout/"  
    # REGISTER = "register/"

    
# ==================== КОЛЬОРИ (Для фронтенду або звітів) ====================
class Colors:
    PRIMARY = "#3498db"
    SUCCESS = "#27ae60"
    WARNING = "#f39c12"
    DANGER = "#e74c3c"
    EVENT_ONLINE = "#9b59b6"
    EVENT_OFFLINE = "#34495e"


# # ==================== НАЛАШТУВАННЯ (SETTINGS) ====================
# # Обмеження
# MAX_EVENT_TITLE_LENGTH = 200
# MIN_EVENT_TITLE_LENGTH = 5
# MAX_PARTICIPANTS = 1000
# MIN_PARTICIPANTS = 1

# # Час
# REGISTRATION_DEADLINE_HOURS = 24  # За скільки годин до події закривається реєстрація
# TICKET_EXPIRE_DAYS = 30  # Час дії квитка

# # Файли
# EVENT_IMAGE_MAX_SIZE = 5 * 1024 * 1024  # 5MB
# ALLOWED_IMAGE_TYPES = ['image/jpeg', 'image/png', 'image/gif']

# # Пагінація
# DEFAULT_PAGE_SIZE = 20
# MAX_PAGE_SIZE = 100

# # ==================== ШЛЯХИ (URLs & PATHS) ====================