<svelte:options runes={true} />

<script>
  let { user = null, busy = false, onSave, onCancel } = $props();

  let username = $state('');
  let password = $state('');
  let role = $state('user');

  const isEditing = $derived(Boolean(user?._id));
  const needsPassword = $derived(!isEditing);
  const errors = $derived({
    username: username.trim().length < 3 ? 'El usuario debe tener al menos 3 caracteres.' : '',
    password:
      needsPassword && password.trim().length < 4
        ? 'La contraseña debe tener al menos 4 caracteres.'
        : ''
  });
  const isValid = $derived(!errors.username && !errors.password);

  $effect(() => {
    username = user?.username ?? '';
    role = user?.role ?? 'user';
    password = '';
  });

  function submitForm(event) {
    event.preventDefault();
    if (!isValid || busy) {
      return;
    }

    const payload = {
      username: username.trim(),
      role
    };

    if (password.trim()) {
      payload.password = password.trim();
    }

    onSave(payload);
  }
</script>

<form class="panel form-panel" onsubmit={submitForm}>
  <div class="section-heading">
    <div>
      <p class="eyebrow">{isEditing ? 'Administración' : 'Alta'}</p>
      <h3>{isEditing ? 'Editar usuario' : 'Crear usuario'}</h3>
    </div>
    <button type="button" class="ghost-button" onclick={onCancel}>Cancelar</button>
  </div>

  <label>
    Usuario
    <input bind:value={username} placeholder="nombre.usuario" />
    {#if errors.username}
      <span class="field-error">{errors.username}</span>
    {/if}
  </label>

  <label>
    Contraseña {isEditing ? '(opcional)' : ''}
    <input bind:value={password} type="password" placeholder="••••••••" />
    {#if errors.password}
      <span class="field-error">{errors.password}</span>
    {/if}
  </label>

  <label>
    Rol
    <select bind:value={role}>
      <option value="user">user</option>
      <option value="admin">admin</option>
    </select>
  </label>

  <button type="submit" disabled={!isValid || busy}>
    {busy ? 'Guardando...' : isEditing ? 'Actualizar usuario' : 'Crear usuario'}
  </button>
</form>
