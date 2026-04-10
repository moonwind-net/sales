import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import cartService from '../services/cartService'

export const useCartStore = defineStore('cart', () => {
  const items = ref([])
  const loading = ref(false)
  const error = ref(null)

  const totalPrice = computed(() => {
    return items.value.reduce((sum, item) => {
      return sum + (parseFloat(item.product.price) * item.quantity)
    }, 0)
  })

  const itemCount = computed(() => {
    return items.value.length
  })

  async function fetchCart() {
    loading.value = true
    error.value = null
    try {
      const result = await cartService.getCart()
      if (result.success) {
        items.value = result.data.items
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

  async function addToCart(productId, quantity) {
    loading.value = true
    error.value = null
    try {
      const result = await cartService.addToCart(productId, quantity)
      if (result.success) {
        await fetchCart()
        return true
      } else {
        error.value = result.error
        return false
      }
    } catch (err) {
      error.value = err.message
      return false
    } finally {
      loading.value = false
    }
  }

  async function updateCartItem(itemId, quantity) {
    loading.value = true
    error.value = null
    try {
      const result = await cartService.updateCartItem(itemId, quantity)
      if (result.success) {
        await fetchCart()
        return true
      } else {
        error.value = result.error
        return false
      }
    } catch (err) {
      error.value = err.message
      return false
    } finally {
      loading.value = false
    }
  }

  async function removeCartItem(itemId) {
    loading.value = true
    error.value = null
    try {
      const result = await cartService.removeCartItem(itemId)
      if (result.success) {
        await fetchCart()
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

  async function clearCart() {
    loading.value = true
    error.value = null
    try {
      const result = await cartService.clearCart()
      if (result.success) {
        items.value = []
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

  return {
    items,
    loading,
    error,
    totalPrice,
    itemCount,
    fetchCart,
    addToCart,
    updateCartItem,
    removeCartItem,
    clearCart
  }
})
