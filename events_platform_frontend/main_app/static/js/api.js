class EventPlatformAPI {
    constructor() {
        this.baseURL = '/api';
    }


    async register(userData) {
        try {
            const response = await fetch(`${this.baseURL}/auth/register/`, {  
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                    'X-CSRFToken': this.getCSRFToken()
                },
                body: JSON.stringify(userData)
            });
            
            if (!response.ok) {
                const errorData = await response.json();
                throw errorData;
            }
            
            return await response.json();
        } catch (error) {
            console.error('Registration error:', error);
            throw error;
        }
    }


    async login(credentials) {
        try {
            const response = await fetch(`${this.baseURL}/auth/login/`, {  
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                    'X-CSRFToken': this.getCSRFToken()
                },
                body: JSON.stringify(credentials)
            });
            
            if (!response.ok) {
                const errorData = await response.json();
                throw errorData;
            }
            
            return await response.json();
        } catch (error) {
            console.error('Login error:', error);
            throw error;
        }
    }


    async getEvents() {
        const token = localStorage.getItem('access_token');
        const response = await fetch(`${this.baseURL}/events/`, {
            headers: {
                'Authorization': `Bearer ${token}`
            }
        });
        return await response.json();
    }

    async getSpeakers() {
        const token = localStorage.getItem('access_token');
        const response = await fetch(`${this.baseURL}/speakers/`, {
            headers: {
                'Authorization': `Bearer ${token}`
            }
        });
        return await response.json();
    }

    getCSRFToken() {
        const csrfToken = document.querySelector('[name=csrfmiddlewaretoken]');
        return csrfToken ? csrfToken.value : '';
    }

    saveTokens(tokens) {
        localStorage.setItem('access_token', tokens.access);
        localStorage.setItem('refresh_token', tokens.refresh);
    }

    isAuthenticated() {
        return !!localStorage.getItem('access_token');
    }

    logout() {
        localStorage.removeItem('access_token');
        localStorage.removeItem('refresh_token');
        window.location.href = '/';
    }
}

window.eventPlatformAPI = new EventPlatformAPI();