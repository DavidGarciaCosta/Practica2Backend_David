<svelte:options runes={true} />

<script>
  import { login, register } from '../services/auth.js';
  import { pushToast, setSession } from '../state/app.svelte.js';

  let { onLoggedIn } = $props();

  let mode = $state('login');
  let username = $state('');
  let password = $state('');
  let confirmPassword = $state('');
  let busy = $state(false);
  let errorMessage = $state('');

  const isRegister = $derived(mode === 'register');
  const formTitle = $derived(isRegister ? 'Crear cuenta' : 'Iniciar sesión');

  function validate() {
    if (username.trim().length < 3) {
      return 'El usuario debe tener al menos 3 caracteres.';
    }

    if (password.trim().length < 4) {
      return 'La contraseña debe tener al menos 4 caracteres.';
    }

    if (isRegister && password !== confirmPassword) {
      return 'Las contraseñas no coinciden.';
    }

    return '';
  }

  async function handleSubmit(event) {
    event.preventDefault();
    errorMessage = validate();

    if (errorMessage || busy) {
      return;
    }

    busy = true;

    try {
      if (isRegister) {
        await register({
          username: username.trim(),
          password: password.trim()
        });

        pushToast('Cuenta creada correctamente. Ya puedes iniciar sesión.', 'success');
        mode = 'login';
        confirmPassword = '';
      } else {
        const response = await login({
          username: username.trim(),
          password: password.trim()
        });

        setSession(response.token);
        pushToast(`Bienvenido, ${username.trim()}.`, 'success');
        onLoggedIn();
      }
    } catch (error) {
      errorMessage = error.message;
    } finally {
      busy = false;
    }
  }
</script>

<section class="login-shell">
  <div class="login-copy">
    <p class="eyebrow">Práctica PW2</p>
    <h1>Frontend completo en Svelte 5 con autenticación JWT y roles</h1>
    <p>
      La aplicación consume la API de productos y usuarios, protege vistas privadas y
      utiliza runes para manejar estado, derivados y efectos.
    </p>

    <div class="feature-list">
      <article class="feature-item">
        <strong>JWT y roles</strong>
        <p>Accesos diferenciados para usuario y administrador.</p>
      </article>
      <article class="feature-item">
        <strong>CRUD completo</strong>
        <p>Productos y usuarios con feedback visual en tiempo real.</p>
      </article>
      <article class="feature-item">
        <strong>Runes de Svelte 5</strong>
        <p>Estado, derivados, efectos y props usados de forma real.</p>
      </article>
    </div>
  </div>

  <form class="login-card" onsubmit={handleSubmit}>
    <div class="section-heading">
      <div>
        <p class="eyebrow">{isRegister ? 'Registro' : 'Acceso'}</p>
        <h2>{formTitle}</h2>
      </div>
      <button
        type="button"
        class="ghost-button"
        onclick={() => {
          mode = isRegister ? 'login' : 'register';
          errorMessage = '';
        }}
      >
        {isRegister ? 'Tengo cuenta' : 'Crear cuenta'}
      </button>
    </div>

    <label>
      Usuario
      <input bind:value={username} autocomplete="username" />
    </label>

    <label>
      Contraseña
      <input bind:value={password} type="password" autocomplete="current-password" />
    </label>

    {#if isRegister}
      <label>
        Repite la contraseña
        <input bind:value={confirmPassword} type="password" autocomplete="new-password" />
      </label>
    {/if}

    {#if errorMessage}
      <p class="banner-error">{errorMessage}</p>
    {/if}

    <button type="submit" disabled={busy}>
      {busy ? 'Procesando...' : isRegister ? 'Crear cuenta' : 'Entrar'}
    </button>

    <p class="muted">Usuarios por defecto del seed: admin/admin123 y user/user123.</p>
  </form>
</section>
