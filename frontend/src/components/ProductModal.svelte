<svelte:options runes={true} />

<script>
  import { getApiBaseUrl } from '../services/api.js';

  let { product, onClose } = $props();

  const imageUrl = $derived(
    product?.imagen ? `${getApiBaseUrl().replace(/\/api$/, '')}/uploads/${product.imagen}` : null
  );
</script>

{#if product}
  <div
    class="modal-backdrop"
    role="button"
    tabindex="0"
    onclick={onClose}
    onkeydown={(event) => {
      if (event.key === 'Enter' || event.key === ' ') {
        onClose();
      }
    }}
  >
    <section
      class="modal-card"
      role="dialog"
      aria-modal="true"
      tabindex="-1"
      onclick={(event) => event.stopPropagation()}
      onkeydown={(event) => event.stopPropagation()}
    >
      <div class="section-heading">
        <div>
          <p class="eyebrow">Detalle</p>
          <h3>{product.nombre}</h3>
        </div>
        <button class="ghost-button" onclick={onClose}>Cerrar</button>
      </div>

      {#if imageUrl}
        <img class="modal-image" src={imageUrl} alt={`Imagen de ${product.nombre}`} />
      {/if}

      <div class="detail-grid">
        <div>
          <span class="muted">Precio</span>
          <strong>{Number(product.precio).toFixed(2)} €</strong>
        </div>
        <div>
          <span class="muted">Categoría</span>
          <strong>{product.categoria || 'General'}</strong>
        </div>
        <div>
          <span class="muted">Estado</span>
          <strong>{product.activo === false ? 'No activo' : 'Activo'}</strong>
        </div>
        <div>
          <span class="muted">Identificador</span>
          <strong>{product._id}</strong>
        </div>
        <div>
          <span class="muted">Imagen</span>
          <strong>{product.imagen || 'Sin imagen'}</strong>
        </div>
      </div>
    </section>
  </div>
{/if}
