import api from './api'

const productService = {
  async getProducts(page = 1, limit = 20, categoryId = null, keyword = '', sort = 'created_desc') {
    const params = {
      page,
      limit,
      sort
    }
    if (categoryId) {
      params.category_id = categoryId
    }
    if (keyword) {
      params.keyword = keyword
    }
    const response = await api.get('/products', { params })
    return response.data
  },

  async getProductDetail(productId) {
    const response = await api.get(`/products/${productId}`)
    return response.data
  },

  async searchProducts(keyword, page = 1, limit = 20) {
    const response = await api.get('/products/search', {
      params: { keyword, page, limit }
    })
    return response.data
  },

  async getCategories() {
    const response = await api.get('/products/categories')
    return response.data
  },

  async getAdminProducts() {
    const response = await api.get('/products/admin')
    return response.data
  },

  async createProduct(productData) {
    const response = await api.post('/products/admin', productData)
    return response.data
  },

  async updateProduct(productId, productData) {
    const response = await api.put(`/products/admin/${productId}`, productData)
    return response.data
  },

  async deleteProduct(productId) {
    const response = await api.delete(`/products/admin/${productId}`)
    return response.data
  }
}

export default productService
