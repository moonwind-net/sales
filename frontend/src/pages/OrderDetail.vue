<template>
  <div class="order-detail-page">
    <h1>注文詳細</h1>

    <div v-if="loading" class="loading">読み込み中...</div>
    <div v-else-if="!order" class="not-found">
      <p>注文が見つかりません</p>
    </div>
    <div v-else class="order-detail">
      <div class="detail-section">
        <h2>注文情報</h2>
        <div class="detail-row">
          <span class="label">注文番号:</span>
          <span>{{ order.order_number }}</span>
        </div>
        <div class="detail-row">
          <span class="label">注文日:</span>
          <span>{{ formatDate(order.ordered_at) }}</span>
        </div>
        <div class="detail-row">
          <span class="label">ステータス:</span>
          <span :class="'status-' + order.status">
            {{ getStatusLabel(order.status) }}
          </span>
        </div>
      </div>

      <div class="detail-section">
        <h2>配送先住所</h2>
        <div class="detail-row">
          <span class="label">郵便番号:</span>
          <span>{{ order.address.postal_code }}</span>
        </div>
        <div class="detail-row">
          <span class="label">都道府県:</span>
          <span>{{ order.address.prefecture }}</span>
        </div>
        <div class="detail-row">
          <span class="label">市区町村:</span>
          <span>{{ order.address.city }}</span>
        </div>
        <div class="detail-row">
          <span class="label">住所:</span>
          <span>{{ order.address.address_line1 }} {{ order.address.address_line2 }}</span>
        </div>
        <div class="detail-row">
          <span class="label">電話番号:</span>
          <span>{{ order.address.phone }}</span>
        </div>
      </div>

      <div class="detail-section">
        <h2>注文商品</h2>
        <table class="items-table">
          <thead>
            <tr>
              <th>商品名</th>
              <th class="text-right">単価</th>
              <th class="text-right">数量</th>
              <th class="text-right">小計</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="item in order.items" :key="item.id">
              <td>{{ item.product_name }}</td>
              <td class="text-right">¥{{ formatPrice(item.unit_price) }}</td>
              <td class="text-right">{{ item.quantity }}</td>
              <td class="text-right">¥{{ formatPrice(item.subtotal) }}</td>
            </tr>
          </tbody>
        </table>
      </div>

      <div class="detail-section">
        <h2>注文合計</h2>
        <div class="detail-row">
          <span class="label">支払い方法:</span>
          <span>{{ getPaymentLabel(order.payment_method) }}</span>
        </div>
        <div class="detail-row">
          <span class="label">合計金額:</span>
          <span class="total-amount">¥{{ formatPrice(order.total_amount) }}</span>
        </div>
      </div>

      <div class="button-group">
        <RouterLink to="/orders" class="btn-back">
          注文一覧に戻る
        </RouterLink>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRoute } from 'vue-router'
import orderService from '../services/orderService'

const route = useRoute()
const order = ref(null)
const loading = ref(false)

onMounted(async () => {
  loading.value = true
  try {
    const orderId = parseInt(route.params.id)
    const result = await orderService.getOrderDetail(orderId)
    if (result.success) {
      order.value = result.data.order
    }
  } finally {
    loading.value = false
  }
})

const formatPrice = (price) => {
  return parseInt(price).toLocaleString()
}

const formatDate = (dateString) => {
  const date = new Date(dateString)
  return date.toLocaleDateString('ja-JP', { year: 'numeric', month: 'long', day: 'numeric' })
}

const getStatusLabel = (status) => {
  const statusMap = {
    'pending': '確認待ち',
    'confirmed': '確認済み',
    'processing': '処理中',
    'shipped': '発送済み',
    'delivered': '配達完了',
    'cancelled': 'キャンセル'
  }
  return statusMap[status] || status
}

const getPaymentLabel = (method) => {
  const methodMap = {
    'credit_card': 'クレジットカード',
    'bank_transfer': '銀行振込',
    'convenient_store': 'コンビニ決済'
  }
  return methodMap[method] || method
}
</script>

<style scoped>
.order-detail-page {
  background: white;
  padding: 20px;
  border-radius: 4px;
}

.order-detail-page h1 {
  margin-bottom: 20px;
  color: #000000d9;
}

.loading,
.not-found {
  text-align: center;
  padding: 40px;
  color: #8c8c8c;
}

.order-detail {
  display: flex;
  flex-direction: column;
  gap: 24px;
}

.detail-section {
  border: 1px solid var(--border-color);
  border-radius: 4px;
  padding: 20px;
}

.detail-section h2 {
  font-size: 18px;
  margin-bottom: 16px;
  border-bottom: 2px solid var(--primary-color);
  padding-bottom: 8px;
  color: #000000d9;
}

.detail-row {
  display: flex;
  justify-content: space-between;
  padding: 8px 0;
  border-bottom: 1px solid var(--border-color);
  font-size: 14px;
}

.detail-row:last-child {
  border-bottom: none;
}

.label {
  font-weight: 600;
  color: #595959;
  width: 150px;
}

.status-confirmed,
.status-processing,
.status-shipped,
.status-delivered {
  color: var(--success-color);
  font-weight: 600;
}

.status-pending {
  color: var(--warning-color);
  font-weight: 600;
}

.status-cancelled {
  color: var(--error-color);
  font-weight: 600;
}

.items-table {
  width: 100%;
  border-collapse: collapse;
}

.items-table th {
  background-color: var(--background-color);
  padding: 12px;
  text-align: left;
  font-weight: 600;
  border-bottom: 2px solid var(--border-color);
}

.items-table td {
  padding: 12px;
  border-bottom: 1px solid var(--border-color);
}

.items-table .text-right {
  text-align: right;
}

.total-amount {
  font-size: 18px;
  font-weight: 700;
  color: var(--primary-color);
}

.button-group {
  display: flex;
  gap: 10px;
  margin-top: 20px;
}

.btn-back {
  padding: 8px 16px;
  background-color: var(--primary-color);
  color: white;
  text-decoration: none;
  border-radius: 2px;
  transition: background-color 0.3s;
  display: inline-block;
}

.btn-back:hover {
  background-color: #40a9ff;
}
</style>
