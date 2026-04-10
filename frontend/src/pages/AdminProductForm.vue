<template>
  <div class="admin-product-form">
    <h3>{{ product?.id ? '商品編集' : '新規商品' }}</h3>
    <form @submit.prevent="saveProduct">
      <div class="form-group">
        <label>名前</label>
        <input v-model="form.name" required />
      </div>

      <div class="form-group">
        <label>説明</label>
        <textarea v-model="form.description" rows="3"></textarea>
      </div>

      <div class="form-group">
        <label>価格</label>
        <input v-model.number="form.price" type="number" min="0" required />
      </div>

      <div class="form-group">
        <label>カテゴリ</label>
        <select v-model.number="form.category_id" required>
          <option value="">選択してください</option>
          <option v-for="category in categories" :key="category.id" :value="category.id">
            {{ category.name }}
          </option>
        </select>
      </div>

      <div class="form-group">
        <label>画像URL</label>
        <input v-model="form.image_url" />
      </div>

      <div class="form-group">
        <label>在庫</label>
        <input v-model.number="form.stock" type="number" min="0" required />
      </div>

      <div class="form-group checkbox">
        <label>
          <input type="checkbox" v-model="form.is_active" /> 有効
        </label>
      </div>

      <div class="form-actions">
        <button class="btn btn-primary" type="submit" :disabled="saving">
          {{ saving ? '保存中...' : '保存' }}
        </button>
        <button class="btn btn-secondary" type="button" @click="$emit('cancel')">キャンセル</button>
      </div>

      <p v-if="error" class="status status-error">{{ error }}</p>
    </form>
  </div>
</template>

<script setup>
import { reactive, ref, watch, onMounted } from 'vue'
import productService from '../services/productService'

const props = defineProps({
  product: { type: Object, default: null }
})

const emit = defineEmits(['saved', 'cancel'])

const form = reactive({
  name: '',
  description: '',
  price: 0,
  category_id: null,
  image_url: '',
  stock: 0,
  is_active: true
})

const categories = ref([])
const saving = ref(false)
const error = ref(null)

watch(
  () => props.product,
  (value) => {
    if (value) {
      Object.assign(form, {
        name: value.name,
        description: value.description,
        price: Number(value.price),
        category_id: value.category_id,
        image_url: value.image_url,
        stock: Number(value.stock),
        is_active: value.is_active
      })
    } else {
      Object.assign(form, {
        name: '',
        description: '',
        price: 0,
        category_id: null,
        image_url: '',
        stock: 0,
        is_active: true
      })
    }
  },
  { immediate: true }
)

const loadCategories = async () => {
  try {
    const result = await productService.getCategories()
    categories.value = result.data.categories
  } catch (err) {
    console.error('Failed to load categories:', err)
  }
}

const saveProduct = async () => {
  saving.value = true
  error.value = null
  try {
    if (props.product && props.product.id) {
      await productService.updateProduct(props.product.id, form)
    } else {
      await productService.createProduct(form)
    }
    emit('saved')
  } catch (err) {
    error.value = err.response?.data?.error || err.message
  } finally {
    saving.value = false
  }
}

onMounted(() => {
  loadCategories()
})
</script>

<style scoped>
.admin-product-form {
  margin-top: 20px;
  border: 1px solid #ddd;
  padding: 16px;
  border-radius: 4px;
  background: white;
}

.form-group {
  margin-bottom: 12px;
}

.form-group label {
  display: block;
  margin-bottom: 4px;
}

.form-group input,
.form-group textarea,
.form-group select {
  width: 100%;
  padding: 8px;
  border: 1px solid #ddd;
  border-radius: 4px;
}

.checkbox {
  display: flex;
  align-items: center;
}

.form-actions {
  margin-top: 16px;
  display: flex;
  gap: 8px;
}

.status-error {
  margin-top: 8px;
  color: #d9534f;
}
</style>