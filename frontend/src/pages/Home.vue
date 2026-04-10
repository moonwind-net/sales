<template>
  <div class="home-page">
    <div class="hero">
      <h1>商品購入与履历照会システムへようこそ</h1>
      <p>最高のショッピング体験をお楽しみください</p>
      <RouterLink to="/products" class="btn-large">
        商品を見る
      </RouterLink>
    </div>

    <section class="featured-section">
      <h2>おすすめ商品</h2>
      <div v-if="productStore.loading" class="loading">読み込み中...</div>
      <div v-else-if="productStore.products.length === 0" class="empty">
        商品が見つかりません
      </div>
      <div v-else class="products-grid">
        <ProductCard 
          v-for="product in productStore.products" 
          :key="product.id" 
          :product="product"
        />
      </div>
    </section>

    <section class="features">
      <div class="feature">
        <h3>🛍️ 豊富な商品</h3>
        <p>厳選された商品を取り揃えています</p>
      </div>
      <div class="feature">
        <h3>🛒 簡単購入</h3>
        <p>シンプルで使いやすいカート機能</p>
      </div>
      <div class="feature">
        <h3>📜 履歴管理</h3>
        <p>購入履歴を簡単に確認できます</p>
      </div>
      <div class="feature">
        <h3>🔒 安全決済</h3>
        <p>安全な決済システムでお取引</p>
      </div>
    </section>
  </div>
</template>

<script setup>
import { onMounted } from 'vue'
import { useProductStore } from '../stores/productStore'
import ProductCard from '../components/ProductCard.vue'

const productStore = useProductStore()

onMounted(async () => {
  await productStore.fetchProducts(1, 8)
})
</script>

<style scoped>
.home-page {
  width: 100%;
}

.hero {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  padding: 80px 20px;
  text-align: center;
  border-radius: 4px;
  margin-bottom: 40px;
}

.hero h1 {
  font-size: 40px;
  margin: 0 0 10px 0;
}

.hero p {
  font-size: 18px;
  margin: 0 0 30px 0;
  opacity: 0.9;
}

.btn-large {
  display: inline-block;
  padding: 12px 30px;
  background-color: white;
  color: #667eea;
  text-decoration: none;
  border-radius: 4px;
  font-weight: 600;
  transition: all 0.3s;
}

.btn-large:hover {
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
}

.featured-section {
  margin-bottom: 60px;
}

.featured-section h2 {
  font-size: 28px;
  margin-bottom: 20px;
  color: #000000d9;
}

.products-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(250px, 1fr));
  gap: 20px;
}

.loading,
.empty {
  text-align: center;
  padding: 40px;
  color: #8c8c8c;
  font-size: 16px;
}

.features {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 20px;
  margin-top: 40px;
  padding-top: 40px;
  border-top: 1px solid var(--border-color);
}

.feature {
  padding: 20px;
  background: white;
  border-radius: 4px;
  border: 1px solid var(--border-color);
  text-align: center;
  transition: all 0.3s;
}

.feature:hover {
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
  border-color: var(--primary-color);
}

.feature h3 {
  font-size: 18px;
  margin-bottom: 10px;
  color: #000000d9;
}

.feature p {
  color: #8c8c8c;
  margin: 0;
}

@media (max-width: 768px) {
  .hero {
    padding: 40px 20px;
  }

  .hero h1 {
    font-size: 28px;
  }

  .hero p {
    font-size: 16px;
  }

  .products-grid {
    grid-template-columns: repeat(auto-fill, minmax(180px, 1fr));
    gap: 15px;
  }
}
</style>
