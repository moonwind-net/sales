<template>
  <div class="cart-page">
    <h1>ショッピングカート</h1>

    <div v-if="cartStore.loading" class="loading">読み込み中...</div>
    <div v-else-if="cartStore.items.length === 0" class="empty-cart">
      <p>カートは空です</p>
      <RouterLink to="/products" class="btn-primary">
        商品一覧に戻る
      </RouterLink>
    </div>
    <div v-else class="cart-container">
      <div class="cart-items">
        <div class="cart-header">
          <div class="col-product">商品</div>
          <div class="col-price">価格</div>
          <div class="col-quantity">数量</div>
          <div class="col-subtotal">小計</div>
          <div class="col-action">操作</div>
        </div>

        <div v-for="item in cartStore.items" :key="item.id" class="cart-item">
          <div class="col-product">
            <div class="product-name">{{ item.product.name }}</div>
            <div class="product-category">{{ item.product.category_name }}</div>
          </div>
          <div class="col-price">¥{{ formatPrice(item.product.price) }}</div>
          <div class="col-quantity">
            <div class="quantity-control">
              <button @click="decreaseQuantity(item.id, item.quantity)">−</button>
              <input v-model.number="item.quantity" type="number" min="1" :max="item.product.stock">
              <button @click="increaseQuantity(item.id, item.quantity)">+</button>
            </div>
          </div>
          <div class="col-subtotal">
            ¥{{ formatPrice(item.product.price * item.quantity) }}
          </div>
          <div class="col-action">
            <button @click="removeItem(item.id)" class="btn-remove">
              削除
            </button>
          </div>
        </div>
      </div>

      <div class="cart-summary">
        <h2>合計</h2>
        <div class="summary-row">
          <span>小計:</span>
          <span>¥{{ formatPrice(cartStore.totalPrice) }}</span>
        </div>
        <div class="summary-row">
          <span>送料:</span>
          <span>¥0</span>
        </div>
        <div class="summary-row total">
          <span>合計:</span>
          <span>¥{{ formatPrice(cartStore.totalPrice) }}</span>
        </div>

        <RouterLink to="/checkout" class="btn-checkout">
          注文手続きへ
        </RouterLink>

        <RouterLink to="/products" class="btn-continue">
          買い物を続ける
        </RouterLink>
      </div>
    </div>

    <div v-if="cartStore.error" class="error-message">
      {{ cartStore.error }}
    </div>
  </div>
</template>

<script setup>
import { onMounted } from 'vue'
import { useCartStore } from '../stores/cartStore'

const cartStore = useCartStore()

onMounted(async () => {
  await cartStore.fetchCart()
})

const formatPrice = (price) => {
  return parseInt(price).toLocaleString()
}

const increaseQuantity = async (itemId, currentQuantity) => {
  await cartStore.updateCartItem(itemId, currentQuantity + 1)
}

const decreaseQuantity = async (itemId, currentQuantity) => {
  if (currentQuantity > 1) {
    await cartStore.updateCartItem(itemId, currentQuantity - 1)
  }
}

const removeItem = async (itemId) => {
  await cartStore.removeCartItem(itemId)
}
</script>

<style scoped>
.cart-page {
  background: white;
  padding: 20px;
  border-radius: 4px;
}

.cart-page h1 {
  margin-bottom: 20px;
  color: #000000d9;
}

.loading {
  text-align: center;
  padding: 40px;
}

.empty-cart {
  text-align: center;
  padding: 60px 20px;
}

.empty-cart p {
  font-size: 18px;
  color: #8c8c8c;
  margin-bottom: 20px;
}

.btn-primary {
  display: inline-block;
  padding: 10px 30px;
  background-color: var(--primary-color);
  color: white;
  text-decoration: none;
  border-radius: 2px;
  transition: background-color 0.3s;
}

.btn-primary:hover {
  background-color: #40a9ff;
}

.cart-container {
  display: grid;
  grid-template-columns: 1fr 300px;
  gap: 20px;
}

.cart-items {
  border: 1px solid var(--border-color);
  border-radius: 4px;
  overflow: hidden;
}

.cart-header {
  display: grid;
  grid-template-columns: 1fr 100px 100px 100px 80px;
  gap: 20px;
  padding: 16px;
  background-color: var(--background-color);
  font-weight: 600;
  font-size: 14px;
}

.cart-item {
  display: grid;
  grid-template-columns: 1fr 100px 100px 100px 80px;
  gap: 20px;
  padding: 16px;
  border-bottom: 1px solid var(--border-color);
  align-items: center;
}

.product-name {
  font-weight: 500;
  color: #000000d9;
}

.product-category {
  font-size: 12px;
  color: #8c8c8c;
  margin-top: 4px;
}

.quantity-control {
  display: flex;
  align-items: center;
  border: 1px solid var(--border-color);
  border-radius: 2px;
  overflow: hidden;
}

.quantity-control button {
  padding: 4px 8px;
  background: white;
  border: none;
  cursor: pointer;
  transition: background-color 0.3s;
}

.quantity-control button:hover {
  background-color: var(--background-color);
}

.quantity-control input {
  width: 40px;
  border: none;
  outline: none;
  text-align: center;
  font-size: 14px;
}

.btn-remove {
  padding: 4px 12px;
  background-color: var(--error-color);
  color: white;
  border: none;
  border-radius: 2px;
  cursor: pointer;
  font-size: 12px;
  transition: background-color 0.3s;
}

.btn-remove:hover {
  background-color: #ff7875;
}

.cart-summary {
  background: white;
  border: 1px solid var(--border-color);
  border-radius: 4px;
  padding: 16px;
  height: fit-content;
  position: sticky;
  top: 100px;
}

.cart-summary h2 {
  font-size: 18px;
  margin-bottom: 16px;
  color: #000000d9;
}

.summary-row {
  display: flex;
  justify-content: space-between;
  padding: 8px 0;
  font-size: 14px;
  border-bottom: 1px solid var(--border-color);
}

.summary-row.total {
  font-size: 18px;
  font-weight: 700;
  color: var(--primary-color);
  border: none;
  margin: 16px 0;
  padding: 8px 0;
}

.btn-checkout {
  display: block;
  width: 100%;
  padding: 12px;
  background-color: var(--primary-color);
  color: white;
  text-decoration: none;
  text-align: center;
  border-radius: 2px;
  margin-bottom: 10px;
  transition: background-color 0.3s;
}

.btn-checkout:hover {
  background-color: #40a9ff;
}

.btn-continue {
  display: block;
  width: 100%;
  padding: 10px;
  background-color: white;
  color: var(--primary-color);
  text-decoration: none;
  text-align: center;
  border: 1px solid var(--primary-color);
  border-radius: 2px;
  transition: all 0.3s;
  font-size: 14px;
}

.btn-continue:hover {
  background-color: #f0f5ff;
}

.error-message {
  color: var(--error-color);
  padding: 10px;
  background-color: #fff1f0;
  border-radius: 2px;
  margin-top: 10px;
  border-left: 4px solid var(--error-color);
}

@media (max-width: 768px) {
  .cart-container {
    grid-template-columns: 1fr;
  }

  .cart-header,
  .cart-item {
    grid-template-columns: 1fr 80px;
    gap: 10px;
  }

  .col-price,
  .col-subtotal,
  .col-quantity,
  .col-action {
    display: none;
  }

  .cart-summary {
    position: static;
  }
}
</style>
