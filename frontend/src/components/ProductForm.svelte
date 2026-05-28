<svelte:options runes={true} />

<script>
  let { product = null, busy = false, onSave, onCancel } = $props();

  let nombre = $state('');
  let categoria = $state('General');
  let precio = $state('');
  let activo = $state(true);
  let imagen = $state(null);

  const isEditing = $derived(Boolean(product?._id));
  const errors = $derived({
    nombre: nombre.trim().length < 3 ? 'El nombre debe tener al menos 3 caracteres.' : '',
    categoria: categoria.trim().length < 2 ? 'La categoría debe tener al menos 2 caracteres.' : '',
    precio: precio === '' || Number(precio) <= 0 ? 'El precio debe ser mayor que 0.' : ''
  });
  const isValid = $derived(!errors.nombre && !errors.categoria && !errors.precio);

  $effect(() => {
    nombre = product?.nombre ?? '';
    categoria = product?.categoria ?? 'General';
    precio = product?.precio ?? '';
    activo = product?.activo ?? true;
    imagen = null;
  });

  function submitForm(event) {
    event.preventDefault();
    if (!isValid || busy) {
      return;
    }

    onSave({
      nombre: nombre.trim(),
      categoria: categoria.trim(),
      precio: Number(precio),
      activo,
      imagen
    });
  }
</script>

<form class="panel form-panel" onsubmit={submitForm}>
  <div class="section-heading">
    <div>
      <p class="eyebrow">{isEditing ? 'Edición' : 'Alta'}</p>
      <h3>{isEditing ? 'Actualizar producto' : 'Nuevo producto'}</h3>
    </div>
    <button type="button" class="ghost-button" onclick={onCancel}>Cancelar</button>
  </div>

  <label>
    Nombre
    <input bind:value={nombre} placeholder="Ej. Portátil gaming" />
    {#if errors.nombre}
      <span class="field-error">{errors.nombre}</span>
    {/if}
  </label>

  <label>
    Categoría
    <input bind:value={categoria} placeholder="Ej. Informática" />
    {#if errors.categoria}
      <span class="field-error">{errors.categoria}</span>
    {/if}
  </label>

  <label>
    Precio
    <input bind:value={precio} type="number" min="0.01" step="0.01" placeholder="799.99" />
    {#if errors.precio}
      <span class="field-error">{errors.precio}</span>
    {/if}
  </label>

  <label class="checkbox-row">
    <input bind:checked={activo} type="checkbox" />
    Producto activo
  </label>

  <label>
    Imagen {isEditing ? '(opcional, no se actualiza en PUT)' : '(opcional)'}
    <input
      type="file"
      accept="image/*"
      onchange={(event) => {
        imagen = event.currentTarget.files?.[0] ?? null;
      }}
    />
  </label>

  <button type="submit" disabled={!isValid || busy}>
    {busy ? 'Guardando...' : isEditing ? 'Guardar cambios' : 'Crear producto'}
  </button>
</form>
