<svelte:options runes={true} />

<script>
  import UserForm from '../components/UserForm.svelte';
  import UserRow from '../components/UserRow.svelte';
  import { createUser, deleteUser, getUsers, updateUser } from '../services/users.js';
  import { appState, invalidateUsers, pushToast } from '../state/app.svelte.js';

  let { token, currentUser } = $props();

  let loading = $state(false);
  let saving = $state(false);
  let editingUser = $state(null);
  let showForm = $state(false);

  $effect(() => {
    if (!token || currentUser?.role !== 'admin') {
      return;
    }

    appState.usersRefreshKey;
    currentUser?.role;

    void loadUsers();
  });

  async function loadUsers() {
    loading = true;

    try {
      appState.users = await getUsers(token);
      appState.usersLoaded = true;
    } catch (error) {
      pushToast(error.message, 'error');
    } finally {
      loading = false;
    }
  }

  async function handleSave(payload) {
    saving = true;

    try {
      if (editingUser?._id) {
        await updateUser(token, editingUser._id, payload);
        pushToast('Usuario actualizado.', 'success');
      } else {
        await createUser(token, payload);
        pushToast('Usuario creado.', 'success');
      }

      editingUser = null;
      showForm = false;
      invalidateUsers();
    } catch (error) {
      pushToast(error.message, 'error');
    } finally {
      saving = false;
    }
  }

  async function handleDelete(user) {
    if (currentUser?.id === user._id) {
      pushToast('No debes eliminar el usuario de tu sesión actual.', 'error');
      return;
    }

    const confirmed = window.confirm(`¿Eliminar al usuario ${user.username}?`);
    if (!confirmed) {
      return;
    }

    try {
      await deleteUser(token, user._id);
      pushToast('Usuario eliminado.', 'success');
      invalidateUsers();
    } catch (error) {
      pushToast(error.message, 'error');
    }
  }
</script>

<section class="page-grid">
  <div class="hero-grid">
    <div class="panel hero-panel">
      <p class="eyebrow">Administración</p>
      <h2>Usuarios y roles</h2>
      <p>
        Esta zona sólo es accesible para administradores. Permite consultar usuarios,
        crear nuevos accesos, cambiar roles y dar de baja cuentas.
      </p>
    </div>
    <div class="stats-grid">
      <article class="stat-card accent-orange">
        <span class="stat-label">Cuentas cargadas</span>
        <strong>{appState.users.length}</strong>
      </article>
      <article class="stat-card accent-green">
        <span class="stat-label">Admins</span>
        <strong>{appState.users.filter((user) => user.role === 'admin').length}</strong>
      </article>
      <article class="stat-card">
        <span class="stat-label">Usuarios</span>
        <strong>{appState.users.filter((user) => user.role === 'user').length}</strong>
      </article>
    </div>
  </div>

  <section class="panel">
    <div class="section-heading">
      <div>
        <p class="eyebrow">CRUD de usuarios</p>
        <h3>{appState.users.length} cuentas cargadas</h3>
      </div>
      <button
        onclick={() => {
          editingUser = null;
          showForm = !showForm;
        }}
      >
        {showForm ? 'Ocultar formulario' : 'Nuevo usuario'}
      </button>
    </div>
  </section>

  <div class="content-split">
    {#if showForm}
      <div class="side-column">
        <UserForm
          user={editingUser}
          busy={saving}
          onSave={handleSave}
          onCancel={() => {
            editingUser = null;
            showForm = false;
          }}
        />
      </div>
    {/if}

    <section class="users-list">
      {#if loading}
        <div class="panel empty-state">
          <div class="spinner"></div>
          <p>Cargando usuarios...</p>
        </div>
      {:else if appState.users.length === 0}
        <div class="panel empty-state">
          <p>No hay usuarios disponibles.</p>
        </div>
      {:else}
        {#each appState.users as user (user._id)}
          <UserRow
            {user}
            currentUserId={currentUser?.id}
            onEdit={(item) => {
              editingUser = item;
              showForm = true;
              window.scrollTo({ top: 0, behavior: 'smooth' });
            }}
            onDelete={handleDelete}
          />
        {/each}
      {/if}
    </section>
  </div>
</section>
