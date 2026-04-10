<template>
  <div class="checkout-page">
    <h1>ご注文手続き</h1>

    <div class="checkout-container">
      <div class="checkout-form">
        <h2>1. 配送先住所</h2>
        <form @submit.prevent="handleSubmit">
          <div class="form-group">
            <label for="postal_code">郵便番号</label>
            <input 
              id="postal_code"
              v-model="form.postal_code" 
              type="text" 
              placeholder="123-4567"
              required
            >
          </div>

          <div class="form-row">
            <div class="form-group">
              <label for="prefecture">都道府県</label>
              <input 
                id="prefecture"
                v-model="form.prefecture" 
                type="text"
                required
              >
            </div>
            <div class="form-group">
              <label for="city">市区町村</label>
              <input 
                id="city"
                v-model="form.city" 
                type="text"
                required
              >
            </div>
          </div>

          <div class="form-group">
            <label for="address_line1">住所（番地）</label>
            <input 
              id="address_line1"
              v-model="form.address_line1" 
              type="text"
              required
            >
          </div>

          <div class="form-group">
            <label for="address_line2">建物名など（任意）</label>
            <input 
              id="address_line2"
              v-model="form.address_line2" 
              type="text"
            >
          </div>

          <div class="form-group">
            <label for="phone">電話番号</label>
            <input 
              id="phone"
              v-model="form.phone" 
              type="tel"
              required
            >
          </div>

          <h2 style="margin-top: 30px;">2. 支払い方法</h2>
          <div class="form-group">
            <label for="payment_method">支払い方法を選択</label>
            <select v-model="form.payment_method" id="payment_method" required>
              <option value="">選択してください</option>
              <option value="credit_card">クレジットカード</option>
              <option value="bank_transfer">銀行振込</option>
              <option value="convenient_store">コンビニ決済</option>
            </select>
          </div>

          <h2 style="margin-top: 30px;">3. 注文確認</h2>
          <div class="order-summary">
            <h3>ご注文商品</h3>
            <div v-for="item in cartStore.items" :key="item.id" class="order-item">
              <span>{{ item.product.name }} × {{ item.quantity }}</span>
              <span>¥{{ formatPrice(item.product.price * item.quantity) }}</span>
            </div>
            <div class="order-total">
              <span>合計:</span>
              <span>¥{{ formatPrice(cartStore.totalPrice) }}</span>
            </div>
          </div>

          <div v-if="error" class="error-message">
            {{ error }}
          </div>

          <button type="submit" class="btn-submit" :disabled="loading">
            {{ loading ? '処理中...' : '注文確定' }}
          </button>
        </form>
      </div>

      <div class="checkout-sidebar">
        <h3>注文サマリー</h3>
        <div class="summary-items">
          <div v-for="item in cartStore.items" :key="item.id" class="summary-item">
            <div>{{ item.product.name }}</div>
            <div>¥{{ formatPrice(item.product.price * item.quantity) }}</div>
          </div>
        </div>
        <div class="summary-total">
          <div>合計:</div>
          <div>¥{{ formatPrice(cartStore.totalPrice) }}</div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { reactive, ref } from 'vue'
import { useRouter } from 'vue-router'
import { useCartStore } from '../stores/cartStore'
import orderService from '../services/orderService'

const router = useRouter()
const cartStore = useCartStore()
const loading = ref(false)
const error = ref('')

const form = reactive({
  postal_code: '',
  prefecture: '',
  city: '',
  address_line1: '',
  address_line2: '',
  phone: '',
  payment_method: ''
})

const formatPrice = (price) => {
  return parseInt(price).toLocaleString()
}

const handleSubmit = async () => {
  loading.value = true
  error.value = ''

  try {
    // 住所を追加して取得
    const addressRes = await orderService.addAddress(
      form.postal_code,
      form.prefecture,
      form.city,
      form.address_line1,
      form.phone,
      form.address_line2
    )

    if (!addressRes.success) {
      error.value = '住所の追加に失敗しました'
      loading.value = false
      return
    }

    const addressId = addressRes.data.address.id

    // 注文を作成
    const orderRes = await orderService.createOrder(
      addressId,
      form.payment_method
    )

    if (orderRes.success) {
      // 注文完了画面へリダイレクト
      router.push({
        name: 'OrderDetail',
        params: { id: orderRes.data.order.id }
      })
    } else {
      error.value = orderRes.error || '注文の作成に失敗しました'
    }
  } catch (err) {
    error.value = err.message || '予期しないエラーが発生しました'
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.checkout-page {
  background: white;
  padding: 20px;
  border-radius: 4px;
}

.checkout-page h1 {
  margin-bottom: 20px;
  color: #000000d9;
}

.checkout-container {
  display: grid;
  grid-template-columns: 1fr 300px;
  gap: 20px;
}

.checkout-form {
  border: 1px solid var(--border-color);
  padding: 20px;
  border-radius: 4px;
}

.checkout-form h2 {
  font-size: 18px;
  margin-bottom: 16px;
  color: #000000d9;
  border-bottom: 2px solid var(--primary-color);
  padding-bottom: 8px;
}

.form-group {
  margin-bottom: 16px;
}

.form-group label {
  display: block;
  margin-bottom: 6px;
  font-weight: 500;
}

.form-group input,
.form-group select {
  width: 100%;
  padding: 8px 12px;
  border: 1px solid var(--border-color);
  border-radius: 2px;
  font-size: 14px;
  transition: border-color 0.3s;
}

.form-group input:focus,
.form-group select:focus {
  outline: none;
  border-color: var(--primary-color);
  box-shadow: 0 0 0 2px rgba(24, 144, 255, 0.2);
}

.form-row {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 12px;
}

.order-summary {
  background-color: var(--background-color);
  padding: 16px;
  border-radius: 4px;
  margin-bottom: 20px;
}

.order-summary h3 {
  margin-bottom: 12px;
  color: #000000d9;
}

.order-item {
  display: flex;
  justify-content: space-between;
  padding: 8px 0;
  border-bottom: 1px solid var(--border-color);
  font-size: 14px;
}

.order-total {
  display: flex;
  justify-content: space-between;
  padding: 12px 0 8px 0;
  font-weight: 700;
  font-size: 16px;
  color: var(--primary-color);
  border-top: 2px solid var(--border-color);
}

.error-message {
  color: var(--error-color);
  padding: 10px;
  background-color: #fff1f0;
  border-radius: 2px;
  margin-bottom: 16px;
  border-left: 4px solid var(--error-color);
}

.btn-submit {
  width: 100%;
  padding: 12px;
  background-color: var(--primary-color);
  color: white;
  border: none;
  border-radius: 2px;
  font-size: 16px;
  cursor: pointer;
  transition: background-color 0.3s;
}

.btn-submit:hover:not(:disabled) {
  background-color: #40a9ff;
}

.btn-submit:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

.checkout-sidebar {
  background: white;
  border: 1px solid var(--border-color);
  border-radius: 4px;
  padding: 16px;
  height: fit-content;
  position: sticky;
  top: 100px;
}

.checkout-sidebar h3 {
  margin-bottom: 12px;
  color: #000000d9;
}

.summary-items {
  border-bottom: 1px solid var(--border-color);
  padding-bottom: 12px;
  margin-bottom: 12px;
  max-height: 300px;
  overflow-y: auto;
}

.summary-item {
  display: flex;
  justify-content: space-between;
  font-size: 12px;
  padding: 6px 0;
  border-bottom: 1px solid #f0f0f0;
}

.summary-total {
  display: flex;
  justify-content: space-between;
  font-weight: 700;
  font-size: 16px;
  color: var(--primary-color);
}

@media (max-width: 768px) {
  .checkout-container {
    grid-template-columns: 1fr;
  }

  .checkout-sidebar {
    position: static;
  }

  .form-row {
    grid-template-columns: 1fr;
  }
}
</style>
