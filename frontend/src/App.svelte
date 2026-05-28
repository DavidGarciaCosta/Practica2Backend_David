<svelte:options runes={true} />

<script>
  import NavBar from './components/NavBar.svelte';
  import ToastHost from './components/ToastHost.svelte';
  import LoginPage from './pages/LoginPage.svelte';
  import ProductsPage from './pages/ProductsPage.svelte';
  import ProfilePage from './pages/ProfilePage.svelte';
  import UsersPage from './pages/UsersPage.svelte';
  import {
    appState,
    clearSession,
    navigate,
    pushToast,
    setRoute,
    syncSessionStorage
  } from './state/app.svelte.js';

  function readRoute() {
    const route = window.location.hash.replace('#', '') || 'login';
    setRoute(route);
  }

  const isAuthenticated = $derived(Boolean(appState.auth.token && appState.auth.user));
  const isAdmin = $derived(appState.auth.user?.role === 'admin');
  const currentUserName = $derived(appState.auth.user?.username || 'Invitado');
  const activeProductsCount = $derived(
    appState.products.filter((product) => product.activo !== false).length
  );

  $effect(() => {
    syncSessionStorage();
  });

  $effect(() => {
    const route = appState.route;
    const authenticated = isAuthenticated;
    const admin = isAdmin;

    if (!authenticated && route !== 'login') {
      navigate('login');
      return;
    }

    if (authenticated && route === 'login') {
      navigate('products');
      return;
    }

    if (route === 'users' && !admin) {
      navigate('products');
    }
  });

  function logout() {
    clearSession();
    pushToast(`Hasta pronto, ${currentUserName}.`, 'success');
    navigate('login');
  }

  readRoute();
</script>

<svelte:window onhashchange={readRoute} />

<div class="app-shell">
  {#if isAuthenticated}
    <NavBar
      currentRoute={appState.route}
      user={appState.auth.user}
      {isAdmin}
      onNavigate={navigate}
      onLogout={logout}
    />

    <main class="content-shell">
      {#if appState.route === 'products'}
        <ProductsPage token={appState.auth.token} currentUser={appState.auth.user} />
      {:else if appState.route === 'profile'}
        <ProfilePage
          user={appState.auth.user}
          productsCount={appState.products.length}
          activeProductsCount={activeProductsCount}
        />
      {:else if appState.route === 'users' && isAdmin}
        <UsersPage token={appState.auth.token} currentUser={appState.auth.user} />
      {/if}
    </main>
  {:else}
    <main class="content-shell auth-shell">
      <LoginPage onLoggedIn={() => navigate('products')} />
    </main>
  {/if}

  <ToastHost toasts={appState.ui.toasts} />
</div>
