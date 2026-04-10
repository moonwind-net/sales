<template>
  <div class="login-page">
    <div class="login-container">
      <h1>ログイン</h1>
      <form @submit.prevent="handleLogin">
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
          <label for="password">パスワード</label>
          <input 
            id="password"
            v-model="form.password" 
            type="password" 
            required
          >
        </div>

        <div v-if="authStore.error" class="error-message">
          {{ authStore.error }}
        </div>

        <button type="submit" class="btn-primary" :disabled="authStore.loading">
          {{ authStore.loading ? 'ログイン中...' : 'ログイン' }}
        </button>

        <p class="register-link">
          アカウントがございませんか？ 
          <RouterLink to="/register">登録</RouterLink>
        </p>

        <div class="demo-info">
          <h3>デモアカウント</h3>
          <p>メール: test@example.com</p>
          <p>パスワード: test</p>
        </div>
      </form>
    </div>
  </div>
</template>

<script setup>
import { reactive } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '../stores/authStore'

const router = useRouter()
const authStore = useAuthStore()

const form = reactive({
  email: '',
  password: ''
})

const handleLogin = async () => {
  const success = await authStore.login(form.email, form.password)
  if (success) {
    router.push('/')
  }
}
</script>

<style scoped>
.login-page {
  display: flex;
  justify-content: center;
  align-items: center;
  min-height: 600px;
  padding: 20px;
}

.login-container {
  background: white;
  padding: 40px;
  border-radius: 4px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
  max-width: 400px;
  width: 100%;
}

.login-container h1 {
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

.register-link {
  text-align: center;
  margin-top: 20px;
  font-size: 14px;
}

.register-link a {
  color: var(--primary-color);
  text-decoration: none;
  margin-left: 4px;
}

.register-link a:hover {
  text-decoration: underline;
}

.demo-info {
  background-color: #e6f7ff;
  border-left: 4px solid var(--primary-color);
  padding: 12px;
  border-radius: 2px;
  margin-top: 30px;
  font-size: 12px;
}

.demo-info h3 {
  margin: 0 0 8px 0;
  color: var(--primary-color);
}

.demo-info p {
  margin: 2px 0;
  color: #333;
}
</style>
