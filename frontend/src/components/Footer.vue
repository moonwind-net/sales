<template>
  <footer class="footer">
    <div class="footer-content">
      <div class="footer-section">
        <h3>商品購入与履历照会システム</h3>
        <p>オンラインショッピングと簡単な注文管理を提供します。</p>
      </div>
      
      <div class="footer-section">
        <h4>リンク</h4>
        <ul>
          <li><RouterLink to="/">ホーム</RouterLink></li>
          <li><RouterLink to="/products">商品一覧</RouterLink></li>
          <li><RouterLink to="/contact">お問い合わせ</RouterLink></li>
        </ul>
      </div>

      <div class="footer-section">
        <h4>アカウント</h4>
        <ul>
          <li v-if="authStore.isAuthenticated">
            <RouterLink to="/profile">プロフィール</RouterLink>
          </li>
          <li v-if="authStore.isAuthenticated">
            <RouterLink to="/orders">注文履歴</RouterLink>
          </li>
          <li v-if="!authStore.isAuthenticated">
            <RouterLink to="/login">ログイン</RouterLink>
          </li>
          <li v-if="!authStore.isAuthenticated">
            <RouterLink to="/register">登録</RouterLink>
          </li>
        </ul>
      </div>
    </div>

    <div class="footer-bottom">
      <p>&copy; 2024 商品購入与履历照会システム. すべての権利を保有します。</p>
    </div>
  </footer>
</template>

<script setup>
import { useAuthStore } from '../stores/authStore'

const authStore = useAuthStore()
</script>

<style scoped>
.footer {
  background-color: #001529;
  color: white;
  margin-top: 40px;
}

.footer-content {
  max-width: 1200px;
  margin: 0 auto;
  padding: 40px 20px 20px;
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 30px;
}

.footer-section h3,
.footer-section h4 {
  margin-bottom: 12px;
  color: white;
}

.footer-section p {
  font-size: 14px;
  line-height: 1.6;
  opacity: 0.85;
}

.footer-section ul {
  list-style: none;
  padding: 0;
}

.footer-section li {
  padding: 4px 0;
}

.footer-section a {
  color: rgba(255, 255, 255, 0.85);
  text-decoration: none;
  transition: color 0.3s;
  font-size: 14px;
}

.footer-section a:hover {
  color: #1890ff;
}

.footer-bottom {
  text-align: center;
  padding: 20px;
  border-top: 1px solid rgba(255, 255, 255, 0.1);
  font-size: 12px;
  opacity: 0.65;
}

@media (max-width: 768px) {
  .footer-content {
    grid-template-columns: 1fr;
    padding: 20px;
    gap: 20px;
  }
}
</style>
