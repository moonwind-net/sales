<template>
  <div class="product-card">
    <div class="product-image">
      <img :src="product.image_url || 'https://via.placeholder.com/800x600?text=No+Image'" :alt="product.name">
    </div>
    <div class="product-info">
      <h3 class="product-name">{{ product.name }}</h3>
      <p class="product-category">{{ product.category_name }}</p>
      <p class="product-description">{{ product.description }}</p>
      <div class="product-footer">
        <div class="product-price">
          ¥{{ formatPrice(product.price) }}
        </div>
        <RouterLink :to="`/products/${product.id}`" class="btn-view">
          詳細を見る
        </RouterLink>
      </div>
    </div>
  </div>
</template>

<script setup>
defineProps({
  product: {
    type: Object,
    required: true
  }
})

const formatPrice = (price) => {
  return parseInt(price).toLocaleString()
}
</script>

<style scoped>
.product-card {
  background: white;
  border: 1px solid var(--border-color);
  border-radius: 4px;
  overflow: hidden;
  transition: all 0.3s;
  display: flex;
  flex-direction: column;
  height: 100%;
}

.product-card:hover {
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
  border-color: var(--primary-color);
}

.product-image {
  width: 100%;
  aspect-ratio: 4 / 3;
  background-color: var(--background-color);
  overflow: hidden;
}

.product-image img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  transition: transform 0.3s;
}

.product-card:hover .product-image img {
  transform: scale(1.05);
}

.product-info {
  padding: 16px;
  flex: 1;
  display: flex;
  flex-direction: column;
}

.product-name {
  font-size: 16px;
  font-weight: 600;
  margin: 0 0 8px 0;
  color: #000000d9;
}

.product-category {
  font-size: 12px;
  color: #8c8c8c;
  margin: 0 0 8px 0;
}

.product-description {
  font-size: 13px;
  color: #595959;
  margin: 0 0 12px 0;
  flex: 1;
  overflow: hidden;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
}

.product-footer {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-top: auto;
}

.product-price {
  font-size: 18px;
  font-weight: 700;
  color: var(--primary-color);
}

.btn-view {
  padding: 6px 12px;
  background-color: var(--primary-color);
  color: white;
  border: none;
  border-radius: 2px;
  cursor: pointer;
  text-decoration: none;
  font-size: 12px;
  transition: background-color 0.3s;
  display: inline-block;
}

.btn-view:hover {
  background-color: #40a9ff;
}
</style>
