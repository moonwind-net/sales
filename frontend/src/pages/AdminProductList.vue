<template>
  <div class="admin-product-list">
    <h2>商品管理</h2>
    <button class="btn btn-primary" @click="openCreateForm">新規商品追加</button>

    <div v-if="loading" class="status">読み込み中...</div>
    <div v-if="error" class="status status-error">{{ error }}</div>

    <table v-if="!loading && products.length" class="admin-table">
      <thead>
        <tr>
          <th>ID</th>
          <th>名前</th>
          <th>価格</th>
          <th>在庫</th>
          <th>有効</th>
          <th>操作</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="product in products" :key="product.id">
          <td>{{ product.id }}</td>
          <td>{{ product.name }}</td>
          <td>¥{{ product.price }}</td>
          <td>{{ product.stock }}</td>
          <td>{{ product.is_active ? '有効' : '無効' }}</td>
          <td>
            <button class="btn btn-small" @click="editProduct(product)">編集</button>
            <button class="btn btn-danger btn-small" @click="deleteProduct(product.id)">削除</button>
          </td>
        </tr>
      </tbody>
    </table>

    <div v-if="!loading && !products.length" class="status">商品が登録されていません。</div>

    <AdminProductForm
      v-if="showForm"
      :product="selectedProduct"
      @saved="handleSaved"
      @cancel="closeForm"
    />
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import productService from '../services/productService'
import AdminProductForm from './AdminProductForm.vue'

const products = ref([])
const loading = ref(false)
const error = ref(null)
const showForm = ref(false)
const selectedProduct = ref(null)

const loadProducts = async () => {
  loading.value = true
  error.value = null
  try {
    const result = await productService.getAdminProducts()
    products.value = result.data.products
  } catch (err) {
    error.value = err.response?.data?.error || err.message
  } finally {
    loading.value = false
  }
}

const openCreateForm = () => {
  selectedProduct.value = null
  showForm.value = true
}

const editProduct = (product) => {
  selectedProduct.value = { ...product }
  showForm.value = true
}

const deleteProduct = async (productId) => {
  if (!confirm('この商品を削除してもよろしいですか？')) {
    return
  }
  try {
    await productService.deleteProduct(productId)
    await loadProducts()
  } catch (err) {
    error.value = err.response?.data?.error || err.message
  }
}

const handleSaved = async () => {
  showForm.value = false
  await loadProducts()
}

const closeForm = () => {
  showForm.value = false
}

onMounted(() => {
  loadProducts()
})
</script>

<style scoped>
.admin-product-list {
  max-width: 1000px;
  margin: 0 auto;
}

.admin-table {
  width: 100%;
  border-collapse: collapse;
  margin-top: 16px;
}

.admin-table th,
.admin-table td {
  border: 1px solid #ddd;
  padding: 8px;
  text-align: left;
}

.status {
  margin: 16px 0;
}

.status-error {
  color: #d9534f;
}

.btn-small {
  margin-right: 8px;
  padding: 4px 8px;
  font-size: 12px;
}
</style>