import api from './api'

const orderService = {
  async createOrder(addressId, paymentMethod, notes = '') {
    const response = await api.post('/orders', {
      address_id: addressId,
      payment_method: paymentMethod,
      notes
    })
    return response.data
  },

  async getOrders(page = 1, limit = 20, status = null, sort = 'ordered_desc') {
    const params = { page, limit, sort }
    if (status) {
      params.status = status
    }
    const response = await api.get('/orders', { params })
    return response.data
  },

  async getOrderDetail(orderId) {
    const response = await api.get(`/orders/${orderId}`)
    return response.data
  },

  async getStatistics() {
    const response = await api.get('/orders/statistics')
    return response.data
  },

  async getAddresses() {
    const response = await api.get('/orders/0/address')
    return response.data
  },

  async addAddress(postalCode, prefecture, city, addressLine1, phone, addressLine2 = '', isDefault = false) {
    const response = await api.post('/orders/0/address', {
      postal_code: postalCode,
      prefecture,
      city,
      address_line1: addressLine1,
      address_line2: addressLine2,
      phone,
      is_default: isDefault
    })
    return response.data
  }
}

export default orderService
