import { defineStore } from 'pinia'
import { ref } from 'vue'
import authService from '../services/authService'

export const useAuthStore = defineStore('auth', () => {
  const user = ref(authService.getStoredUser())
  const isAuthenticated = ref(authService.isAuthenticated())
  const loading = ref(false)
  const error = ref(null)

  async function login(email, password) {
    loading.value = true
    error.value = null
    try {
      const result = await authService.login(email, password)
      if (result.success) {
        user.value = result.data.user
        isAuthenticated.value = true
        return true
      } else {
        error.value = result.error
        return false
      }
    } catch (err) {
      error.value = err.response?.data?.error || err.response?.data?.details || err.message
      return false
    } finally {
      loading.value = false
    }
  }

  async function register(email, password, name, phone = '') {
    loading.value = true
    error.value = null
    try {
      const result = await authService.register(email, password, name, phone)
      if (result.success) {
        user.value = result.data.user
        isAuthenticated.value = true
        return true
      } else {
        error.value = result.error
        return false
      }
    } catch (err) {
      error.value = err.message
      return false
    } finally {
      loading.value = false
    }
  }

  async function getProfile() {
    try {
      const result = await authService.getProfile()
      if (result.success) {
        user.value = result.data.user
        return true
      }
      return false
    } catch (err) {
      error.value = err.message
      return false
    }
  }

  async function updateProfile(name, phone) {
    loading.value = true
    error.value = null
    try {
      const result = await authService.updateProfile(name, phone)
      if (result.success) {
        user.value = result.data.user
        return true
      } else {
        error.value = result.error
        return false
      }
    } catch (err) {
      error.value = err.message
      return false
    } finally {
      loading.value = false
    }
  }

  function logout() {
    authService.logout()
    user.value = null
    isAuthenticated.value = false
  }

  return {
    user,
    isAuthenticated,
    loading,
    error,
    login,
    register,
    getProfile,
    updateProfile,
    logout
  }
})
