<svelte:options runes={true} />

<script>
  import ProductCard from '../components/ProductCard.svelte';
  import ProductForm from '../components/ProductForm.svelte';
  import ProductModal from '../components/ProductModal.svelte';
  import StatCard from '../components/StatCard.svelte';
  import { createProduct, deleteProduct, getProducts, updateProduct } from '../services/products.js';
  import { appState, invalidateProducts, pushToast } from '../state/app.svelte.js';

  let { token, currentUser } = $props();

  let loading = $state(false);
  let saving = $state(false);
  let selectedProduct = $state(null);
  let editingProduct = $state(null);
  let showForm = $state(false);

  const isAdmin = $derived(currentUser?.role === 'admin');
  const normalizedSearch = $derived(appState.filters.search.trim().toLowerCase());
  const normalizedCategory = $derived(appState.filters.category.trim().toLowerCase());
  const normalizedMinPrice = $derived(
    appState.filters.minPrice === '' ? null : Number(appState.filters.minPrice)
  );
  const normalizedMaxPrice = $derived(
    appState.filters.maxPrice === '' ? null : Number(appState.filters.maxPrice)
  );
  const filteredProducts = $derived.by(() =>
    appState.products.filter((product) => {
      const nameMatches =
        !normalizedSearch || product.nombre.toLowerCase().includes(normalizedSearch);
      const categoryMatches =
        !normalizedCategory ||
        (product.categoria || 'General').toLowerCase().includes(normalizedCategory);
      const activeMatches =
        appState.filters.active === 'all' ||
        (appState.filters.active === 'active' ? product.activo !== false : product.activo === false);
      const price = Number(product.precio);
      const minPriceMatches = normalizedMinPrice === null || price >= normalizedMinPrice;
      const maxPriceMatches = normalizedMaxPrice === null || price <= normalizedMaxPrice;

      return (
        nameMatches &&
        categoryMatches &&
        activeMatches &&
        minPriceMatches &&
        maxPriceMatches
      );
    })
  );
  const productCount = $derived(appState.products.length);
  const activeCount = $derived(appState.products.filter((product) => product.activo !== false).length);
  const pageCount = $derived(Math.max(1, Math.ceil(filteredProducts.length / appState.filters.pageSize)));
  const hasActiveFilters = $derived(
    Boolean(
      appState.filters.search ||
        appState.filters.category ||
        appState.filters.active !== 'all' ||
        appState.filters.minPrice ||
        appState.filters.maxPrice
    )
  );
  const paginatedProducts = $derived.by(() => {
    const start = (appState.filters.page - 1) * appState.filters.pageSize;
    return filteredProducts.slice(start, start + appState.filters.pageSize);
  });

  function resetFilters() {
    appState.filters.search = '';
    appState.filters.category = '';
    appState.filters.active = 'all';
    appState.filters.minPrice = '';
    appState.filters.maxPrice = '';
    appState.filters.page = 1;
  }

  $effect(() => {
    if (!token) {
      return;
    }

    appState.productsRefreshKey;
    currentUser?.role;

    void loadProducts();
  });

  $effect(() => {
    if (appState.filters.page > pageCount) {
      appState.filters.page = pageCount;
    }
  });

  async function loadProducts() {
    loading = true;

    try {
      const products = await getProducts(token);

      appState.products = products.map((product) => ({
        ...product,
        categoria: product.categoria || 'General',
        activo: product.activo !== false
      }));
      appState.productsLoaded = true;
    } catch (error) {
      pushToast(error.message, 'error');
    } finally {
      loading = false;
    }
  }

  async function handleSave(product) {
    saving = true;

    try {
      if (editingProduct?._id) {
        await updateProduct(token, editingProduct._id, product);
        pushToast('Producto actualizado correctamente.', 'success');
      } else {
        await createProduct(token, product);
        resetFilters();
        pushToast('Producto creado correctamente.', 'success');
      }

      editingProduct = null;
      showForm = false;
      appState.filters.page = 1;
      invalidateProducts();
    } catch (error) {
      pushToast(error.message, 'error');
    } finally {
      saving = false;
    }
  }

  async function handleDelete(id) {
    const confirmed = window.confirm('¿Seguro que quieres eliminar este producto?');
    if (!confirmed) {
      return;
    }

    try {
      await deleteProduct(token, id);
      pushToast('Producto eliminado.', 'success');
      invalidateProducts();
    } catch (error) {
      pushToast(error.message, 'error');
    }
  }
</script>

<section class="page-grid">
  <div class="hero-grid">
    <div class="panel hero-panel">
      <p class="eyebrow">Productos</p>
      <h2>Gestión completa de catálogo</h2>
      <p>
        Consulta, filtra, crea, edita y elimina productos usando el backend protegido por
        JWT. Las operaciones de escritura sólo aparecen para administradores.
      </p>
    </div>

    <div class="stats-grid">
      <StatCard label="Total" value={productCount} />
      <StatCard label="Activos" value={activeCount} accent="green" />
      <StatCard label="Visibles" value={filteredProducts.length} accent="orange" />
    </div>
  </div>

  <section class="panel filters-panel">
    <div class="section-heading">
      <div>
        <p class="eyebrow">Búsqueda</p>
        <h3>Filtros del catálogo</h3>
      </div>

      {#if isAdmin}
        <button
          onclick={() => {
            editingProduct = null;
            showForm = !showForm;
          }}
        >
          {showForm ? 'Ocultar formulario' : 'Nuevo producto'}
        </button>
      {/if}
    </div>

    <div class="toolbar-summary">
      <p class="muted">
        {filteredProducts.length} resultados · {activeCount} activos · página {appState.filters.page}
      </p>

      {#if hasActiveFilters}
        <button class="ghost-button" onclick={resetFilters}>Limpiar filtros</button>
      {/if}
    </div>

    <div class="filters-grid filters-grid-wide">
      <label>
        Buscar por nombre
        <input
          bind:value={appState.filters.search}
          placeholder="teclado, monitor..."
          oninput={() => (appState.filters.page = 1)}
        />
      </label>

      <label>
        Categoría
        <input
          bind:value={appState.filters.category}
          placeholder="informática, audio..."
          oninput={() => (appState.filters.page = 1)}
        />
      </label>

      <label>
        Estado
        <select bind:value={appState.filters.active} onchange={() => (appState.filters.page = 1)}>
          <option value="all">Todos</option>
          <option value="active">Activos</option>
          <option value="inactive">No activos</option>
        </select>
      </label>

      <label>
        Precio mínimo
        <input
          bind:value={appState.filters.minPrice}
          type="number"
          min="0"
          step="0.01"
          oninput={() => (appState.filters.page = 1)}
        />
      </label>

      <label>
        Precio máximo
        <input
          bind:value={appState.filters.maxPrice}
          type="number"
          min="0"
          step="0.01"
          oninput={() => (appState.filters.page = 1)}
        />
      </label>
    </div>
  </section>

  <div class="content-split">
    {#if isAdmin && showForm}
      <div class="side-column">
        <ProductForm
          product={editingProduct}
          busy={saving}
          onSave={handleSave}
          onCancel={() => {
            editingProduct = null;
            showForm = false;
          }}
        />
      </div>
    {/if}

    <section class="products-grid">
      {#if loading}
        <div class="panel empty-state">
          <div class="spinner"></div>
          <p>Cargando productos...</p>
        </div>
      {:else if filteredProducts.length === 0}
        <div class="panel empty-state">
          <strong>No hay resultados</strong>
          <p class="muted">Prueba a limpiar filtros o crear un producto nuevo.</p>
        </div>
      {:else}
        {#each paginatedProducts as product (product._id)}
          <ProductCard
            {product}
            canManage={isAdmin}
            onView={(item) => {
              selectedProduct = item;
            }}
            onEdit={(item) => {
              editingProduct = item;
              showForm = true;
              window.scrollTo({ top: 0, behavior: 'smooth' });
            }}
            onDelete={handleDelete}
          />
        {/each}
      {/if}
    </section>
  </div>

  {#if filteredProducts.length > appState.filters.pageSize}
    <section class="panel pagination-bar">
      <button
        class="secondary-button"
        disabled={appState.filters.page <= 1}
        onclick={() => (appState.filters.page -= 1)}
      >
        Anterior
      </button>

      <p class="muted">Página {appState.filters.page} de {pageCount}</p>

      <button
        class="secondary-button"
        disabled={appState.filters.page >= pageCount}
        onclick={() => (appState.filters.page += 1)}
      >
        Siguiente
      </button>
    </section>
  {/if}

  <ProductModal product={selectedProduct} onClose={() => (selectedProduct = null)} />
</section>
