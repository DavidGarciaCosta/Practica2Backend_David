import { apiRequest } from './api.js';

export function getProducts(token, filters = {}) {
  const params = new URLSearchParams();

  if (filters.name) params.set('name', filters.name);
  if (filters.category) params.set('category', filters.category);
  if (filters.active === true || filters.active === false) params.set('active', String(filters.active));
  if (filters.minPrice !== '' && filters.minPrice !== undefined && filters.minPrice !== null) {
    params.set('minPrice', String(filters.minPrice));
  }
  if (filters.maxPrice !== '' && filters.maxPrice !== undefined && filters.maxPrice !== null) {
    params.set('maxPrice', String(filters.maxPrice));
  }

  const query = params.toString();
  return apiRequest(`/productos${query ? `?${query}` : ''}`, { token });
}

export function createProduct(token, product) {
  const formData = new FormData();
  formData.set('nombre', product.nombre);
  formData.set('categoria', product.categoria);
  formData.set('precio', String(product.precio));
  formData.set('activo', String(product.activo));

  if (product.imagen instanceof File) {
    formData.set('imagen', product.imagen);
  }

  return apiRequest('/productos', {
    method: 'POST',
    token,
    body: formData
  });
}

export function updateProduct(token, id, product) {
  return apiRequest(`/productos/${id}`, {
    method: 'PUT',
    token,
    body: {
      nombre: product.nombre,
      categoria: product.categoria,
      precio: Number(product.precio),
      activo: Boolean(product.activo)
    }
  });
}

export function deleteProduct(token, id) {
  return apiRequest(`/productos/${id}`, {
    method: 'DELETE',
    token
  });
}
