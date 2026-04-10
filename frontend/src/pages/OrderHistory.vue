<template>
  <div class="order-history-page">
    <h1>注文履歴</h1>

    <div v-if="loading" class="loading">読み込み中...</div>
    <div v-else-if="orders.length === 0" class="empty">
      <p>注文履歴がありません</p>
    </div>
    <div v-else class="orders-list">
      <div v-for="order in orders" :key="order.id" class="order-card">
        <div class="order-header">
          <div>
            <div class="order-number">注文番号: {{ order.order_number }}</div>
            <div class="order-date">{{ formatDate(order.ordered_at) }}</div>
          </div>
          <div class="order-status" :class="'status-' + order.status">
            {{ getStatusLabel(order.status) }}
          </div>
        </div>

        <div class="order-body">
          <div class="order-items">
            <div v-for="item in order.items" :key="item.id" class="item">
              <span>{{ item.product_name }} × {{ item.quantity }}</span>
              <span>¥{{ formatPrice(item.subtotal) }}</span>
            </div>
          </div>

          <div class="order-total">
            合計: ¥{{ formatPrice(order.total_amount) }}
          </div>
        </div>

        <div class="order-footer">
          <RouterLink :to="`/orders/${order.id}`" class="btn-detail">
            詳細を見る
          </RouterLink>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import orderService from '../services/orderService'

const orders = ref([])
const loading = ref(false)

onMounted(async () => {
  loading.value = true
  try {
    const result = await orderService.getOrders()
    if (result.success) {
      orders.value = result.data.orders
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
  return date.toLocaleDateString('ja-JP')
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
</script>

<style scoped>
.order-history-page {
  background: white;
  padding: 20px;
  border-radius: 4px;
}

.order-history-page h1 {
  margin-bottom: 20px;
  color: #000000d9;
}

.loading,
.empty {
  text-align: center;
  padding: 40px;
  color: #8c8c8c;
}

.orders-list {
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.order-card {
  border: 1px solid var(--border-color);
  border-radius: 4px;
  overflow: hidden;
  transition: all 0.3s;
}

.order-card:hover {
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
  border-color: var(--primary-color);
}

.order-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 16px;
  background-color: var(--background-color);
  border-bottom: 1px solid var(--border-color);
}

.order-number {
  font-weight: 600;
  color: #000000d9;
}

.order-date {
  font-size: 12px;
  color: #8c8c8c;
  margin-top: 4px;
}

.order-status {
  padding: 4px 12px;
  border-radius: 2px;
  font-size: 12px;
  font-weight: 600;
  text-transform: uppercase;
}

.status-confirmed,
.status-processing,
.status-shipped,
.status-delivered {
  background-color: #f6ffed;
  color: var(--success-color);
}

.status-pending {
  background-color: #fff7e6;
  color: var(--warning-color);
}

.status-cancelled {
  background-color: #fff1f0;
  color: var(--error-color);
}

.order-body {
  padding: 16px;
}

.order-items {
  border-bottom: 1px solid var(--border-color);
  padding-bottom: 12px;
  margin-bottom: 12px;
}

.item {
  display: flex;
  justify-content: space-between;
  font-size: 14px;
  padding: 6px 0;
}

.order-total {
  text-align: right;
  font-weight: 600;
  color: var(--primary-color);
  font-size: 16px;
}

.order-footer {
  padding: 12px 16px;
  text-align: right;
  background-color: #fafafa;
}

.btn-detail {
  padding: 6px 16px;
  background-color: var(--primary-color);
  color: white;
  text-decoration: none;
  border-radius: 2px;
  font-size: 12px;
  transition: background-color 0.3s;
  display: inline-block;
}

.btn-detail:hover {
  background-color: #40a9ff;
}
</style>
