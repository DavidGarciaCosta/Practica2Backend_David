const SESSION_KEY = 'pw2-session';

function decodeToken(token) {
  try {
    const [, payload] = token.split('.');
    return JSON.parse(atob(payload));
  } catch {
    return null;
  }
}

function loadStoredSession() {
  if (typeof localStorage === 'undefined') {
    return { token: null, user: null };
  }

  const raw = localStorage.getItem(SESSION_KEY);
  if (!raw) {
    return { token: null, user: null };
  }

  try {
    const session = JSON.parse(raw);
    if (!session?.token) {
      return { token: null, user: null };
    }

    return {
      token: session.token,
      user: decodeToken(session.token)
    };
  } catch {
    return { token: null, user: null };
  }
}

const storedSession = loadStoredSession();

export const appState = $state({
  route: 'login',
  auth: {
    token: storedSession.token,
    user: storedSession.user
  },
  products: [],
  users: [],
  productsLoaded: false,
  usersLoaded: false,
  productsRefreshKey: 0,
  usersRefreshKey: 0,
  filters: {
    search: '',
    category: '',
    active: 'all',
    minPrice: '',
    maxPrice: '',
    page: 1,
    pageSize: 6
  },
  ui: {
    toastId: 0,
    toasts: []
  }
});

export function setRoute(route) {
  appState.route = route;
}

export function navigate(route) {
  window.location.hash = route;
}

export function setSession(token) {
  appState.auth.token = token;
  appState.auth.user = decodeToken(token);
}

export function clearSession() {
  appState.auth.token = null;
  appState.auth.user = null;
  appState.products = [];
  appState.users = [];
  appState.productsLoaded = false;
  appState.usersLoaded = false;
}

export function syncSessionStorage() {
  if (typeof localStorage === 'undefined') {
    return;
  }

  if (!appState.auth.token) {
    localStorage.removeItem(SESSION_KEY);
    return;
  }

  localStorage.setItem(
    SESSION_KEY,
    JSON.stringify({
      token: appState.auth.token
    })
  );
}

export function pushToast(message, type = 'info') {
  const id = ++appState.ui.toastId;
  appState.ui.toasts = [...appState.ui.toasts, { id, message, type }];

  window.setTimeout(() => {
    dismissToast(id);
  }, 3200);
}

export function dismissToast(id) {
  appState.ui.toasts = appState.ui.toasts.filter((toast) => toast.id !== id);
}

export function invalidateProducts() {
  appState.productsRefreshKey += 1;
}

export function invalidateUsers() {
  appState.usersRefreshKey += 1;
}
