<template>
  <header class="header">
    <div class="header-container">
      <div class="logo">
        <RouterLink to="/">
          <h1>商品購入与履历照会システム</h1>
        </RouterLink>
      </div>

      <nav class="nav">
        <router-link to="/" class="nav-link">ホーム</router-link>
        <router-link to="/products" class="nav-link">商品一覧</router-link>
        <div class="search-box">
          <input 
            v-model="searchKeyword" 
            type="text" 
            placeholder="商品を検索..." 
            @keyup.enter="handleSearch"
          >
          <button @click="handleSearch">検索</button>
        </div>
      </nav>

      <div class="header-right">
        <div v-if="authStore.isAuthenticated" class="user-menu">
          <RouterLink to="/cart" class="cart-link">
            <span>🛒 カート</span>
            <span v-if="cartStore.itemCount > 0" class="badge">{{ cartStore.itemCount }}</span>
          </RouterLink>
          <div class="dropdown">
            <button class="user-button">{{ authStore.user?.name || 'ユーザー' }}</button>
            <ul class="dropdown-menu">
              <li><RouterLink to="/profile">プロフィール</RouterLink></li>
              <li><RouterLink to="/orders">注文履歴</RouterLink></li>
              <li v-if="authStore.user?.is_admin"><RouterLink to="/admin/products">管理ページ</RouterLink></li>
              <li><a href="#" @click.prevent="handleLogout">ログアウト</a></li>
            </ul>
          </div>
        </div>
        <div v-else class="auth-buttons">
          <RouterLink to="/login" class="btn btn-secondary">ログイン</RouterLink>
          <RouterLink to="/register" class="btn btn-primary">登録</RouterLink>
        </div>
      </div>
    </div>
  </header>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '../stores/authStore'
import { useCartStore } from '../stores/cartStore'

const router = useRouter()
const authStore = useAuthStore()
const cartStore = useCartStore()
const searchKeyword = ref('')

const handleSearch = () => {
  if (searchKeyword.value.trim()) {
    router.push(`/products?keyword=${searchKeyword.value}`)
    searchKeyword.value = ''
  }
}

const handleLogout = () => {
  authStore.logout()
  router.push('/')
}
</script>

<style scoped>
.header {
  background-color: white;
  border-bottom: 1px solid var(--border-color);
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.06);
  position: sticky;
  top: 0;
  z-index: 100;
}

.header-container {
  max-width: 1200px;
  margin: 0 auto;
  padding: 0 20px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  height: 64px;
}

.logo h1 {
  font-size: 18px;
  font-weight: 600;
  color: var(--primary-color);
  margin: 0;
}

.logo a {
  text-decoration: none;
  color: inherit;
}

.nav {
  display: flex;
  align-items: center;
  gap: 20px;
  flex: 1;
  margin-left: 40px;
}

.nav-link {
  color: #000000d9;
  text-decoration: none;
  padding: 4px 12px;
  border-radius: 2px;
  transition: all 0.3s;
}

.nav-link:hover,
.nav-link.router-link-active {
  color: var(--primary-color);
}

.search-box {
  display: flex;
  gap: 8px;
  flex: 1;
  max-width: 300px;
}

.search-box input {
  flex: 1;
  padding: 6px 12px;
  border: 1px solid var(--border-color);
  border-radius: 2px;
  font-size: 14px;
}

.search-box button {
  padding: 6px 16px;
  background-color: var(--primary-color);
  color: white;
  border: none;
  border-radius: 2px;
  cursor: pointer;
  transition: background-color 0.3s;
}

.search-box button:hover {
  background-color: #40a9ff;
}

.header-right {
  display: flex;
  align-items: center;
  gap: 20px;
  margin-left: 20px;
}

.user-menu {
  display: flex;
  align-items: center;
  gap: 20px;
}

.cart-link {
  position: relative;
  text-decoration: none;
  color: inherit;
  display: flex;
  align-items: center;
  gap: 4px;
}

.badge {
  position: absolute;
  top: -8px;
  right: -8px;
  background-color: var(--error-color);
  color: white;
  border-radius: 50%;
  width: 20px;
  height: 20px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 12px;
}

.dropdown {
  position: relative;
}

.user-button {
  background: none;
  border: none;
  cursor: pointer;
  color: inherit;
  font-size: 14px;
  padding: 4px 12px;
}

.dropdown-menu {
  position: absolute;
  top: 100%;
  right: 0;
  background: white;
  border: 1px solid var(--border-color);
  border-radius: 2px;
  min-width: 150px;
  list-style: none;
  padding: 4px 0;
  margin-top: 4px;
  display: none;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.15);
}

.dropdown:hover .dropdown-menu {
  display: block;
}

.dropdown-menu li {
  padding: 0;
}

.dropdown-menu a {
  display: block;
  padding: 8px 16px;
  color: #000000d9;
  text-decoration: none;
  transition: background-color 0.3s;
}

.dropdown-menu a:hover {
  background-color: var(--background-color);
  color: var(--primary-color);
}

.auth-buttons {
  display: flex;
  gap: 12px;
}

.btn {
  padding: 6px 16px;
  border: none;
  border-radius: 2px;
  cursor: pointer;
  text-decoration: none;
  font-size: 14px;
  transition: all 0.3s;
  display: inline-block;
}

.btn-primary {
  background-color: var(--primary-color);
  color: white;
}

.btn-primary:hover {
  background-color: #40a9ff;
}

.btn-secondary {
  background-color: white;
  color: var(--primary-color);
  border: 1px solid var(--primary-color);
}

.btn-secondary:hover {
  color: #40a9ff;
  border-color: #40a9ff;
}

@media (max-width: 768px) {
  .header-container {
    flex-wrap: wrap;
    height: auto;
    padding: 10px 20px;
  }

  .nav {
    display: none;
  }

  .search-box {
    display: none;
  }

  .header-right {
    margin-left: 0;
    width: 100%;
  }
}
</style>
