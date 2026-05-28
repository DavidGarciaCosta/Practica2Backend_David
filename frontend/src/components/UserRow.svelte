<svelte:options runes={true} />

<script>
  let { user, currentUserId, onEdit, onDelete } = $props();
</script>

<article class="user-row panel">
  <div class="user-row-main">
    <h3>{user.username}</h3>
    <p class="muted">ID: {user._id}</p>
  </div>

  <div class="user-meta">
    <span class={`role-pill role-${user.role}`}>{user.role}</span>
    {#if currentUserId === user._id}
      <span class="self-pill">Tu sesión</span>
    {/if}
  </div>

  <div class="user-actions">
    <button class="secondary-button" onclick={() => onEdit(user)}>Editar</button>
    <button
      class="danger-button"
      disabled={currentUserId === user._id}
      onclick={() => onDelete(user)}
    >
      Borrar
    </button>
  </div>
</article>
