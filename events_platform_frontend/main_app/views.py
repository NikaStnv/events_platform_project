from django.shortcuts import render, redirect
from django.contrib import messages
from .services import BackendAPIClient

def home(request):
    """Головна сторінка з переліком подій"""
    events = BackendAPIClient.get_events()
    return render(request, 'home.html', {'events': events})

def events_list(request):
    """Список усіх подій"""
    events = BackendAPIClient.get_events()
    return render(request, 'events_list.html', {'events': events})

def event_detail(request, event_id):
    """Детальна сторінка події"""
    event = BackendAPIClient.get_event(event_id)
    if not event:
        return render(request, '404.html', status=404)
    
    return render(request, 'event_detail.html', {'event': event})

def speakers_list(request):
    """Список спікерів"""
    speakers = BackendAPIClient.get_speakers()
    return render(request, 'speakers_list.html', {'speakers': speakers})

def speaker_detail(request, speaker_id):
    """Детальна сторінка спікера"""
    speaker = BackendAPIClient.get_speaker(speaker_id)
    if not speaker:
        return render(request, '404.html', status=404)
    
    return render(request, 'speaker_detail.html', {'speaker': speaker})

def login_view(request):
    """Сторінка входу"""
    if request.method == 'POST':
        credentials = {
            'email': request.POST.get('email'),
            'password': request.POST.get('password')
        }
        result = BackendAPIClient.login_user(credentials)
        if result:
            # Зберігаємо токени в сесії
            request.session['access_token'] = result['access']
            request.session['refresh_token'] = result['refresh']
            request.session['user'] = result['user']
            messages.success(request, 'Успішний вхід!')
            return redirect('home')
        else:
            messages.error(request, 'Невірний email або пароль')
    
    return render(request, 'login.html')

def register_view(request):
    """Сторінка реєстрації"""
    if request.method == 'POST':
        user_data = {
            'email': request.POST.get('email'),
            'first_name': request.POST.get('first_name'),
            'last_name': request.POST.get('last_name'),
            'phone': request.POST.get('phone', ''),
            'password': request.POST.get('password'),
            'password_confirm': request.POST.get('password_confirm')
        }
        
        print("=== ФОРМА ОТПРАВЛЕНА ===")
        print("Данные из формы:", user_data)
        
        # Валідація паролів
        if user_data['password'] != user_data['password_confirm']:
            messages.error(request, '❌ Паролі не співпадають')
            return render(request, 'register.html')
        
        if len(user_data['password']) < 8:
            messages.error(request, '❌ Пароль повинен містити至少 8 символів')
            return render(request, 'register.html')
        
        print("🔄 Отправляем запрос в BackendAPIClient...")
        result = BackendAPIClient.register_user(user_data)
        print("📨 Результат от BackendAPIClient:", result)
        
        if result:
            messages.success(request, '✅ Реєстрація успішна! Тепер увійдіть.')
            return redirect('login')
        else:
            messages.error(request, '❌ Помилка реєстрації. Спробуйте інший email.')
    
    return render(request, 'register.html')

def logout_view(request):
    """Вихід з системи"""
    refresh_token = request.session.get('refresh_token')
    if refresh_token:
        BackendAPIClient.logout_user(refresh_token)
    
    # Очищаємо сесію
    request.session.flush()
    messages.success(request, 'Успішний вихід!')
    return redirect('home')

def profile_view(request):
    """Профіль користувача"""
    if not request.session.get('access_token'):
        messages.error(request, 'Будь ласка, увійдіть в систему')
        return redirect('login')
    
    user_data = request.session.get('user', {})
    return render(request, 'profile.html', {'user': user_data})