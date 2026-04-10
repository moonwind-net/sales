<template>
  <div class="product-list-page">
    <div class="sidebar">
      <div class="filter-section">
        <h3>カテゴリ</h3>
        <div class="category-list">
          <label v-for="cat in productStore.categories" :key="cat.id" class="category-item">
            <input 
              type="radio" 
              :value="cat.id" 
              v-model.number="selectedCategory"
              @change="handleCategoryChange"
            >
            <span>{{ cat.name }}</span>
          </label>
          <label class="category-item">
            <input 
              type="radio" 
              :value="null" 
              v-model="selectedCategory"
              @change="handleCategoryChange"
            >
            <span>すべて</span>
          </label>
        </div>
      </div>

      <div class="filter-section">
        <h3>ソート</h3>
        <select v-model="sortBy" @change="handleSort">
          <option value="created_desc">新着</option>
          <option value="price_asc">価格（安い順）</option>
          <option value="price_desc">価格（高い順）</option>
          <option value="name_asc">名前（A-Z）</option>
        </select>
      </div>
    </div>

    <div class="content">
      <h1>商品一覧</h1>

      <div v-if="productStore.loading" class="loading">読み込み中...</div>
      <div v-else-if="productStore.products.length === 0" class="empty">
        商品が見つかりません
      </div>
      <div v-else>
        <div class="products-grid">
          <ProductCard 
            v-for="product in productStore.products" 
            :key="product.id" 
            :product="product"
          />
        </div>

        <div v-if="productStore.pagination.totalPages > 1" class="pagination">
          <button 
            @click="previousPage" 
            :disabled="productStore.pagination.currentPage === 1"
          >
            前へ
          </button>
          <span>
            ページ {{ productStore.pagination.currentPage }} / {{ productStore.pagination.totalPages }}
          </span>
          <button 
            @click="nextPage" 
            :disabled="productStore.pagination.currentPage === productStore.pagination.totalPages"
          >
            次へ
          </button>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRoute } from 'vue-router'
import { useProductStore } from '../stores/productStore'
import ProductCard from '../components/ProductCard.vue'

const route = useRoute()
const productStore = useProductStore()
const selectedCategory = ref(null)
const sortBy = ref('created_desc')
const keyword = ref('')

onMounted(async () => {
  await productStore.fetchCategories()
  
  // URLのクエリパラメータから検索キーワードを取得
  if (route.query.keyword) {
    keyword.value = route.query.keyword
    await productStore.searchProducts(keyword.value)
  } else {
    await productStore.fetchProducts(1, 20)
  }
})

const handleCategoryChange = async () => {
  await productStore.fetchProducts(1, 20, selectedCategory.value, '', sortBy.value)
}

const handleSort = async () => {
  await productStore.fetchProducts(1, 20, selectedCategory.value, '', sortBy.value)
}

const nextPage = async () => {
  const nextPageNum = productStore.pagination.currentPage + 1
  await productStore.fetchProducts(nextPageNum, 20, selectedCategory.value, '', sortBy.value)
}

const previousPage = async () => {
  const prevPageNum = productStore.pagination.currentPage - 1
  await productStore.fetchProducts(prevPageNum, 20, selectedCategory.value, '', sortBy.value)
}
</script>

<style scoped>
.product-list-page {
  display: grid;
  grid-template-columns: 200px 1fr;
  gap: 20px;
}

.sidebar {
  background: white;
  padding: 20px;
  border-radius: 4px;
  border: 1px solid var(--border-color);
  height: fit-content;
  position: sticky;
  top: 80px;
}

.filter-section {
  margin-bottom: 20px;
}

.filter-section h3 {
  font-size: 16px;
  margin-bottom: 12px;
  color: #000000d9;
}

.category-list {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.category-item {
  display: flex;
  align-items: center;
  gap: 8px;
  cursor: pointer;
  font-size: 14px;
}

.category-item input {
  cursor: pointer;
}

.category-item span {
  cursor: pointer;
}

.filter-section select {
  width: 100%;
  padding: 6px;
  border: 1px solid var(--border-color);
  border-radius: 2px;
  font-size: 14px;
}

.content {
  background: white;
  padding: 20px;
  border-radius: 4px;
  border: 1px solid var(--border-color);
}

.content h1 {
  margin-bottom: 20px;
  color: #000000d9;
}

.products-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(220px, 1fr));
  gap: 20px;
  margin-bottom: 30px;
}

.loading,
.empty {
  text-align: center;
  padding: 40px;
  color: #8c8c8c;
}

.pagination {
  display: flex;
  justify-content: center;
  align-items: center;
  gap: 20px;
  margin-top: 30px;
  padding-top: 20px;
  border-top: 1px solid var(--border-color);
}

.pagination button {
  padding: 6px 16px;
  border: 1px solid var(--border-color);
  background: white;
  cursor: pointer;
  border-radius: 2px;
  transition: all 0.3s;
}

.pagination button:hover:not(:disabled) {
  border-color: var(--primary-color);
  color: var(--primary-color);
}

.pagination button:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

@media (max-width: 768px) {
  .product-list-page {
    grid-template-columns: 1fr;
  }

  .sidebar {
    position: static;
  }

  .products-grid {
    grid-template-columns: repeat(auto-fill, minmax(150px, 1fr));
  }
}
</style>
