<svelte:options runes={true} />

<script>
  let { currentRoute, user, isAdmin = false, onNavigate, onLogout } = $props();

  const links = $derived([
    { id: 'products', label: 'Productos' },
    { id: 'profile', label: 'Perfil' },
    ...(isAdmin ? [{ id: 'users', label: 'Usuarios' }] : [])
  ]);
</script>

<header class="topbar">
  <div class="topbar-main">
    <div class="topbar-brand">
      <div class="brand-mark">PW2</div>
      <div>
        <p class="eyebrow">PW2 | Svelte 5</p>
        <h1>Panel de productos</h1>
      </div>
    </div>

    <div class="topbar-user">
      <div class="user-chip">
        <strong>{user?.username}</strong>
        <p>{isAdmin ? 'Administrador' : 'Usuario autenticado'}</p>
      </div>
      <button class="secondary-button" onclick={onLogout}>Cerrar sesión</button>
    </div>
  </div>

  <nav class="nav-tabs" aria-label="Navegacion principal">
    {#each links as link}
      <button class:active={currentRoute === link.id} onclick={() => onNavigate(link.id)}>
        {link.label}
      </button>
    {/each}
  </nav>
</header>
