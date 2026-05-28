<svelte:options runes={true} />

<script>
  import StatCard from '../components/StatCard.svelte';

  let { user, productsCount, activeProductsCount } = $props();
</script>

<section class="page-grid">
  <div class="panel hero-panel">
    <p class="eyebrow">Perfil</p>
    <h2>{user.username}</h2>
    <p>
      Esta vista resume el estado de la sesión actual y muestra métricas rápidas de la
      colección cargada en la aplicación.
    </p>
  </div>

  <div class="stats-grid">
    <StatCard label="Rol" value={user.role} accent="orange" />
    <StatCard label="Productos cargados" value={productsCount} />
    <StatCard label="Activos" value={activeProductsCount} accent="green" />
  </div>

  <article class="panel">
    <h3>Información del token</h3>
    <div class="detail-grid">
      <div>
        <span class="muted">Usuario</span>
        <strong>{user.username}</strong>
      </div>
      <div>
        <span class="muted">Rol</span>
        <strong>{user.role}</strong>
      </div>
      <div>
        <span class="muted">ID</span>
        <strong>{user.id}</strong>
      </div>
      <div>
        <span class="muted">Expira</span>
        <strong>{user.exp ? new Date(user.exp * 1000).toLocaleString() : 'No disponible'}</strong>
      </div>
    </div>
  </article>
</section>
