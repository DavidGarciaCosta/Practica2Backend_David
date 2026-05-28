<svelte:options runes={true} />

<script>
  import { getApiBaseUrl } from '../services/api.js';

  let { product, canManage = false, onView, onEdit, onDelete } = $props();

  const imageUrl = $derived(
    product.imagen ? `${getApiBaseUrl().replace(/\/api$/, '')}/uploads/${product.imagen}` : null
  );
</script>

<article class="product-card">
  <div class="product-card-media">
    {#if imageUrl}
      <img src={imageUrl} alt={`Imagen de ${product.nombre}`} />
    {:else}
      <div class="product-fallback">{product.nombre.slice(0, 1).toUpperCase()}</div>
    {/if}
  </div>

  <div class="product-card-body">
    <div class="product-card-top">
      <h3>{product.nombre}</h3>
      <span class:status-active={product.activo !== false} class="status-pill">
        {product.activo === false ? 'No activo' : 'Activo'}
      </span>
    </div>

    <p class="product-price">{Number(product.precio).toFixed(2)} €</p>
    <div class="product-meta-row">
      <span class="tag-soft">{product.categoria || 'General'}</span>
      <span class="muted">ID: {product._id.slice(-6)}</span>
    </div>
  </div>

  <div class="product-card-actions">
    <button class="secondary-button" onclick={() => onView(product)}>Ver detalle</button>

    {#if canManage}
      <button class="secondary-button" onclick={() => onEdit(product)}>Editar</button>
      <button class="danger-button" onclick={() => onDelete(product._id)}>Borrar</button>
    {/if}
  </div>
</article>
