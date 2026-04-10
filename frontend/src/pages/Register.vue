<template>
  <div class="register-page">
    <div class="register-container">
      <h1>会員登録</h1>
      <form @submit.prevent="handleRegister">
        <div class="form-group">
          <label for="email">メールアドレス</label>
          <input 
            id="email"
            v-model="form.email" 
            type="email" 
            required
          >
        </div>

        <div class="form-group">
          <label for="name">ユーザー名</label>
          <input 
            id="name"
            v-model="form.name" 
            type="text" 
            required
          >
        </div>

        <div class="form-group">
          <label for="phone">電話番号</label>
          <input 
            id="phone"
            v-model="form.phone" 
            type="tel"
          >
        </div>

        <div class="form-group">
          <label for="password">パスワード</label>
          <input 
            id="password"
            v-model="form.password" 
            type="password" 
            required
          >
        </div>

        <div class="form-group">
          <label for="confirmPassword">確認パスワード</label>
          <input 
            id="confirmPassword"
            v-model="form.confirmPassword" 
            type="password" 
            required
          >
        </div>

        <div v-if="authStore.error" class="error-message">
          {{ authStore.error }}
        </div>

        <div v-if="passwordError" class="error-message">
          {{ passwordError }}
        </div>

        <button type="submit" class="btn-primary" :disabled="authStore.loading">
          {{ authStore.loading ? '登録中...' : '登録' }}
        </button>

        <p class="login-link">
          既にアカウントをお持ちですか？ 
          <RouterLink to="/login">ログイン</RouterLink>
        </p>
      </form>
    </div>
  </div>
</template>

<script setup>
import { reactive, computed } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '../stores/authStore'

const router = useRouter()
const authStore = useAuthStore()

const form = reactive({
  email: '',
  name: '',
  phone: '',
  password: '',
  confirmPassword: ''
})

const passwordError = computed(() => {
  if (form.password && form.confirmPassword && form.password !== form.confirmPassword) {
    return 'パスワードが一致しません'
  }
  return ''
})

const handleRegister = async () => {
  if (form.password !== form.confirmPassword) {
    return
  }

  const success = await authStore.register(
    form.email,
    form.password,
    form.name,
    form.phone
  )

  if (success) {
    router.push('/')
  }
}
</script>

<style scoped>
.register-page {
  display: flex;
  justify-content: center;
  align-items: center;
  min-height: 600px;
  padding: 20px;
}

.register-container {
  background: white;
  padding: 40px;
  border-radius: 4px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
  max-width: 400px;
  width: 100%;
}

.register-container h1 {
  text-align: center;
  margin-bottom: 30px;
  color: var(--primary-color);
}

.form-group {
  margin-bottom: 20px;
}

.form-group label {
  display: block;
  margin-bottom: 6px;
  font-weight: 500;
}

.form-group input {
  width: 100%;
  padding: 10px;
  border: 1px solid var(--border-color);
  border-radius: 2px;
  font-size: 14px;
  transition: border-color 0.3s;
}

.form-group input:focus {
  outline: none;
  border-color: var(--primary-color);
  box-shadow: 0 0 0 2px rgba(24, 144, 255, 0.2);
}

.btn-primary {
  width: 100%;
  padding: 10px;
  background-color: var(--primary-color);
  color: white;
  border: none;
  border-radius: 2px;
  font-size: 16px;
  cursor: pointer;
  transition: background-color 0.3s;
  margin-top: 10px;
}

.btn-primary:hover:not(:disabled) {
  background-color: #40a9ff;
}

.btn-primary:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

.error-message {
  color: var(--error-color);
  padding: 10px;
  background-color: #fff1f0;
  border-radius: 2px;
  margin-bottom: 20px;
  border-left: 4px solid var(--error-color);
}

.login-link {
  text-align: center;
  margin-top: 20px;
  font-size: 14px;
}

.login-link a {
  color: var(--primary-color);
  text-decoration: none;
  margin-left: 4px;
}

.login-link a:hover {
  text-decoration: underline;
}
</style>
