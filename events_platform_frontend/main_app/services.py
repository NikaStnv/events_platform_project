import requests

class BackendAPIClient:
    BASE_URL = 'http://localhost:8000/api'  # URL бекенду
    
    @staticmethod
    def _get_headers(token=None):
        """Генерує заголовки для запитів"""
        headers = {'Content-Type': 'application/json'}
        if token:
            headers['Authorization'] = f'Bearer {token}'
        return headers
    
    @staticmethod
    def register_user(user_data):
        """Реєстрація користувача"""
        try:
            print(f"Відправка запиту на: {BackendAPIClient.BASE_URL}/auth/register/")
            response = requests.post(
                f'{BackendAPIClient.BASE_URL}/auth/register/',
                json=user_data,
                headers=BackendAPIClient._get_headers()
            )
            
            print(f"Статус відповіді: {response.status_code}")
            print(f"Вміст відповіді: {response.text}")
            
            if response.status_code == 201:
                return response.json()
            else:
                print(f"Помилка реєстрації: {response.status_code} - {response.text}")
                return None
                
        except requests.exceptions.RequestException as e:
            print(f"Мережева помилка: {e}")
            return None
    
    @staticmethod
    def login_user(credentials):
        """Вхід користувача"""
        try:
            response = requests.post(
                f'{BackendAPIClient.BASE_URL}/auth/login/',
                json=credentials,
                headers=BackendAPIClient._get_headers()
            )
            
            if response.status_code == 200:
                return response.json()
            else:
                print(f"Помилка входу: {response.status_code} - {response.text}")
                return None
                
        except requests.exceptions.RequestException as e:
            print(f"Мережева помилка: {e}")
            return None
    
    @staticmethod
    def get_events():
        """Отримати список подій"""
        try:
            response = requests.get(
                f'{BackendAPIClient.BASE_URL}/events/',
                headers=BackendAPIClient._get_headers()
            )
            if response.status_code == 200:
                return response.json()
            return []
        except requests.exceptions.RequestException as e:
            print(f"Помилка отримання подій: {e}")
            return []
    
    @staticmethod
    def get_event(event_id):
        """Отримати деталі події"""
        try:
            response = requests.get(
                f'{BackendAPIClient.BASE_URL}/events/{event_id}/',
                headers=BackendAPIClient._get_headers()
            )
            if response.status_code == 200:
                return response.json()
            return None
        except requests.exceptions.RequestException as e:
            print(f"Помилка отримання події: {e}")
            return None
    
    @staticmethod
    def get_speakers():
        """Отримати список спікерів"""
        try:
            response = requests.get(
                f'{BackendAPIClient.BASE_URL}/speakers/',
                headers=BackendAPIClient._get_headers()
            )
            if response.status_code == 200:
                return response.json()
            return []
        except requests.exceptions.RequestException as e:
            print(f"Помилка отримання спікерів: {e}")
            return []
    
    @staticmethod
    def get_speaker(speaker_id):
        """Отримати деталі спікера"""
        try:
            response = requests.get(
                f'{BackendAPIClient.BASE_URL}/speakers/{speaker_id}/',
                headers=BackendAPIClient._get_headers()
            )
            if response.status_code == 200:
                return response.json()
            return None
        except requests.exceptions.RequestException as e:
            print(f"Помилка отримання спікера: {e}")
            return None
    
    @staticmethod
    def logout_user(refresh_token):
        """Вихід користувача"""
        try:
            response = requests.post(
                f'{BackendAPIClient.BASE_URL}/auth/logout/',
                json={'refresh_token': refresh_token},
                headers=BackendAPIClient._get_headers()
            )
            return response.status_code == 200
        except requests.exceptions.RequestException as e:
            print(f"Помилка виходу: {e}")
            return False