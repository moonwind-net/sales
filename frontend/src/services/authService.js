import api from './api'

const authService = {
  async register(email, password, name, phone = '') {
    const response = await api.post('/auth/register', {
      email,
      password,
      name,
      phone
    })
    return response.data
  },

  async login(email, password) {
    const response = await api.post('/auth/login', {
      email,
      password
    })
    if (response.data.success) {
      localStorage.setItem('accessToken', response.data.data.access_token)
      localStorage.setItem('refreshToken', response.data.data.refresh_token)
      localStorage.setItem('user', JSON.stringify(response.data.data.user))
    }
    return response.data
  },

  async getProfile() {
    const response = await api.get('/auth/profile')
    return response.data
  },

  async updateProfile(name, phone) {
    const response = await api.put('/auth/profile', {
      name,
      phone
    })
    return response.data
  },

  logout() {
    localStorage.removeItem('accessToken')
    localStorage.removeItem('refreshToken')
    localStorage.removeItem('user')
  },

  getStoredUser() {
    const user = localStorage.getItem('user')
    return user ? JSON.parse(user) : null
  },

  isAuthenticated() {
    return !!localStorage.getItem('accessToken')
  }
}

export default authService
