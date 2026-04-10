<template>
  <div class="product-detail-page">
    <div v-if="productStore.loading" class="loading">読み込み中...</div>
    <div v-else-if="!productStore.currentProduct" class="not-found">
      <h1>商品が見つかりません</h1>
      <RouterLink to="/products">商品一覧に戻る</RouterLink>
    </div>
    <div v-else class="product-detail">
      <div class="product-image">
        <img :src="productStore.currentProduct.image_url || 'https://via.placeholder.com/800x600?text=No+Image'" :alt="productStore.currentProduct.name">
      </div>

      <div class="product-info">
        <h1>{{ productStore.currentProduct.name }}</h1>
        <p class="category">{{ productStore.currentProduct.category_name }}</p>
        
        <div class="price">
          ¥{{ formatPrice(productStore.currentProduct.price) }}
        </div>

        <div class="description">
          <h3>商品説明</h3>
          <p>{{ productStore.currentProduct.description }}</p>
        </div>

        <div class="stock">
          <span v-if="productStore.currentProduct.stock > 0" class="in-stock">
            在庫あり: {{ productStore.currentProduct.stock }}個
          </span>
          <span v-else class="out-of-stock">
            在庫なし
          </span>
        </div>

        <div class="quantity-selector">
          <label for="quantity">数量:</label>
          <div class="quantity-input">
            <button @click="decreaseQuantity">−</button>
            <input 
              v-model.number="quantity" 
              type="number" 
              min="1" 
              :max="productStore.currentProduct.stock"
            >
            <button @click="increaseQuantity">+</button>
          </div>
        </div>

        <button 
          @click="handleAddToCart" 
          class="btn-add-cart"
          :disabled="cartStore.loading || productStore.currentProduct.stock === 0"
        >
          {{ cartStore.loading ? 'カート追加中...' : 'カートに追加' }}
        </button>

        <div v-if="cartStore.error" class="error-message">
          {{ cartStore.error }}
        </div>

        <div v-if="successMessage" class="success-message">
          {{ successMessage }}
        </div>

        <RouterLink to="/products" class="back-link">商品一覧に戻る</RouterLink>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useProductStore } from '../stores/productStore'
import { useCartStore } from '../stores/cartStore'

const route = useRoute()
const router = useRouter()
const productStore = useProductStore()
const cartStore = useCartStore()

const quantity = ref(1)
const successMessage = ref('')

onMounted(async () => {
  const productId = parseInt(route.params.id)
  await productStore.fetchProductDetail(productId)
})

const formatPrice = (price) => {
  return parseInt(price).toLocaleString()
}

const increaseQuantity = () => {
  if (quantity.value < productStore.currentProduct.stock) {
    quantity.value++
  }
}

const decreaseQuantity = () => {
  if (quantity.value > 1) {
    quantity.value--
  }
}

const handleAddToCart = async () => {
  const success = await cartStore.addToCart(
    productStore.currentProduct.id,
    quantity.value
  )
  
  if (success) {
    successMessage.value = 'カートに追加しました'
    quantity.value = 1
    setTimeout(() => {
      successMessage.value = ''
    }, 3000)
  }
}
</script>

<style scoped>
.product-detail-page {
  background: white;
  padding: 20px;
  border-radius: 4px;
}

.loading,
.not-found {
  text-align: center;
  padding: 40px;
}

.not-found {
  color: #8c8c8c;
}

.not-found a {
  display: inline-block;
  margin-top: 20px;
  padding: 8px 16px;
  background-color: var(--primary-color);
  color: white;
  text-decoration: none;
  border-radius: 2px;
}

.product-detail {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 40px;
}

.product-image {
  background-color: var(--background-color);
  border-radius: 4px;
  overflow: hidden;
  aspect-ratio: 1;
}

.product-image img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.product-info h1 {
  font-size: 28px;
  margin-bottom: 10px;
  color: #000000d9;
}

.category {
  color: #8c8c8c;
  margin-bottom: 20px;
}

.price {
  font-size: 32px;
  font-weight: 700;
  color: var(--primary-color);
  margin-bottom: 20px;
}

.description {
  margin-bottom: 20px;
  padding: 20px;
  background-color: var(--background-color);
  border-radius: 4px;
}

.description h3 {
  margin-bottom: 10px;
}

.description p {
  line-height: 1.6;
  color: #595959;
}

.stock {
  margin-bottom: 20px;
  font-weight: 500;
}

.in-stock {
  color: var(--success-color);
}

.out-of-stock {
  color: var(--error-color);
}

.quantity-selector {
  display: flex;
  align-items: center;
  gap: 12px;
  margin-bottom: 20px;
}

.quantity-input {
  display: flex;
  align-items: center;
  border: 1px solid var(--border-color);
  border-radius: 2px;
  overflow: hidden;
}

.quantity-input button {
  padding: 6px 12px;
  background: white;
  border: none;
  cursor: pointer;
  transition: background-color 0.3s;
}

.quantity-input button:hover {
  background-color: var(--background-color);
}

.quantity-input input {
  width: 60px;
  border: none;
  outline: none;
  text-align: center;
  font-size: 16px;
}

.btn-add-cart {
  width: 100%;
  padding: 12px;
  background-color: var(--primary-color);
  color: white;
  border: none;
  border-radius: 2px;
  font-size: 16px;
  cursor: pointer;
  transition: background-color 0.3s;
  margin-bottom: 20px;
}

.btn-add-cart:hover:not(:disabled) {
  background-color: #40a9ff;
}

.btn-add-cart:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

.error-message {
  color: var(--error-color);
  padding: 10px;
  background-color: #fff1f0;
  border-radius: 2px;
  margin-bottom: 10px;
  border-left: 4px solid var(--error-color);
}

.success-message {
  color: var(--success-color);
  padding: 10px;
  background-color: #f6ffed;
  border-radius: 2px;
  margin-bottom: 10px;
  border-left: 4px solid var(--success-color);
}

.back-link {
  display: inline-block;
  color: var(--primary-color);
  text-decoration: none;
}

.back-link:hover {
  text-decoration: underline;
}

@media (max-width: 768px) {
  .product-detail {
    grid-template-columns: 1fr;
    gap: 20px;
  }

  .product-info h1 {
    font-size: 20px;
  }

  .price {
    font-size: 24px;
  }
}
</style>
