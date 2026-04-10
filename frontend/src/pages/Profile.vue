<template>
  <div class="profile-page">
    <h1>プロフィール</h1>

    <div v-if="loading" class="loading">読み込み中...</div>
    <div v-else class="profile-container">
      <div class="profile-form">
        <form @submit.prevent="handleSave">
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
            <label for="email">メールアドレス</label>
            <input 
              id="email"
              v-model="form.email" 
              type="email" 
              disabled
            >
            <small>メールアドレスは変更できません</small>
          </div>

          <div class="form-group">
            <label for="phone">電話番号</label>
            <input 
              id="phone"
              v-model="form.phone" 
              type="tel"
            >
          </div>

          <div v-if="authStore.error" class="error-message">
            {{ authStore.error }}
          </div>

          <div v-if="successMessage" class="success-message">
            {{ successMessage }}
          </div>

          <button type="submit" class="btn-save" :disabled="authStore.loading">
            {{ authStore.loading ? '保存中...' : '保存' }}
          </button>
        </form>
      </div>

      <div class="profile-stats">
        <div class="stat-card">
          <h3>注文数</h3>
          <p class="stat-value">{{ stats.order_count }}</p>
        </div>
        <div class="stat-card">
          <h3>総購入金額</h3>
          <p class="stat-value">¥{{ formatPrice(stats.total_spend) }}</p>
        </div>
        <div class="stat-card">
          <h3>平均購入金額</h3>
          <p class="stat-value">¥{{ formatPrice(stats.avg_spend) }}</p>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { useAuthStore } from '../stores/authStore'
import orderService from '../services/orderService'

const authStore = useAuthStore()
const loading = ref(false)
const successMessage = ref('')
const stats = ref({
  order_count: 0,
  total_spend: 0,
  avg_spend: 0
})

const form = reactive({
  name: '',
  email: '',
  phone: ''
})

onMounted(async () => {
  loading.value = true
  try {
    if (authStore.user) {
      form.name = authStore.user.name
      form.email = authStore.user.email
      form.phone = authStore.user.phone || ''
    }

    const result = await orderService.getStatistics()
    if (result.success) {
      stats.value = result.data
    }
  } finally {
    loading.value = false
  }
})

const formatPrice = (price) => {
  return parseInt(price).toLocaleString()
}

const handleSave = async () => {
  const success = await authStore.updateProfile(form.name, form.phone)
  if (success) {
    successMessage.value = 'プロフィールを更新しました'
    setTimeout(() => {
      successMessage.value = ''
    }, 3000)
  }
}
</script>

<style scoped>
.profile-page {
  background: white;
  padding: 20px;
  border-radius: 4px;
}

.profile-page h1 {
  margin-bottom: 20px;
  color: #000000d9;
}

.loading {
  text-align: center;
  padding: 40px;
}

.profile-container {
  display: grid;
  grid-template-columns: 1fr 300px;
  gap: 20px;
}

.profile-form {
  border: 1px solid var(--border-color);
  padding: 20px;
  border-radius: 4px;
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

.form-group input:not(:disabled):focus {
  outline: none;
  border-color: var(--primary-color);
  box-shadow: 0 0 0 2px rgba(24, 144, 255, 0.2);
}

.form-group input:disabled {
  background-color: var(--background-color);
  cursor: not-allowed;
}

.form-group small {
  display: block;
  margin-top: 4px;
  color: #8c8c8c;
  font-size: 12px;
}

.error-message {
  color: var(--error-color);
  padding: 10px;
  background-color: #fff1f0;
  border-radius: 2px;
  margin-bottom: 20px;
  border-left: 4px solid var(--error-color);
}

.success-message {
  color: var(--success-color);
  padding: 10px;
  background-color: #f6ffed;
  border-radius: 2px;
  margin-bottom: 20px;
  border-left: 4px solid var(--success-color);
}

.btn-save {
  width: 100%;
  padding: 10px;
  background-color: var(--primary-color);
  color: white;
  border: none;
  border-radius: 2px;
  font-size: 16px;
  cursor: pointer;
  transition: background-color 0.3s;
}

.btn-save:hover:not(:disabled) {
  background-color: #40a9ff;
}

.btn-save:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

.profile-stats {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.stat-card {
  background: white;
  border: 1px solid var(--border-color);
  border-radius: 4px;
  padding: 16px;
  text-align: center;
  transition: all 0.3s;
}

.stat-card:hover {
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
  border-color: var(--primary-color);
}

.stat-card h3 {
  font-size: 12px;
  color: #8c8c8c;
  margin-bottom: 8px;
}

.stat-value {
  font-size: 24px;
  font-weight: 700;
  color: var(--primary-color);
  margin: 0;
}

@media (max-width: 768px) {
  .profile-container {
    grid-template-columns: 1fr;
  }

  .profile-stats {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
  }
}
</style>
