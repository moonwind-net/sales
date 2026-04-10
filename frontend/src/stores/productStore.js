import { defineStore } from 'pinia'
import { ref } from 'vue'
import productService from '../services/productService'

export const useProductStore = defineStore('product', () => {
  const products = ref([])
  const categories = ref([])
  const currentProduct = ref(null)
  const loading = ref(false)
  const error = ref(null)
  const pagination = ref({
    currentPage: 1,
    totalPages: 1,
    totalItems: 0,
    itemsPerPage: 20
  })

  async function fetchProducts(page = 1, limit = 20, categoryId = null, keyword = '', sort = 'created_desc') {
    loading.value = true
    error.value = null
    try {
      const result = await productService.getProducts(page, limit, categoryId, keyword, sort)
      if (result.success) {
        products.value = result.data.products
        pagination.value = result.data.pagination
        return true
      }
      return false
    } catch (err) {
      error.value = err.message
      return false
    } finally {
      loading.value = false
    }
  }

  async function fetchProductDetail(productId) {
    loading.value = true
    error.value = null
    try {
      const result = await productService.getProductDetail(productId)
      if (result.success) {
        currentProduct.value = result.data.product
        return true
      }
      return false
    } catch (err) {
      error.value = err.message
      return false
    } finally {
      loading.value = false
    }
  }

  async function searchProducts(keyword, page = 1, limit = 20) {
    loading.value = true
    error.value = null
    try {
      const result = await productService.searchProducts(keyword, page, limit)
      if (result.success) {
        products.value = result.data.products
        pagination.value = result.data.pagination
        return true
      }
      return false
    } catch (err) {
      error.value = err.message
      return false
    } finally {
      loading.value = false
    }
  }

  async function fetchCategories() {
    try {
      const result = await productService.getCategories()
      if (result.success) {
        categories.value = result.data.categories
        return true
      }
      return false
    } catch (err) {
      error.value = err.message
      return false
    }
  }

  return {
    products,
    categories,
    currentProduct,
    loading,
    error,
    pagination,
    fetchProducts,
    fetchProductDetail,
    searchProducts,
    fetchCategories
  }
})
