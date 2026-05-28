const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:3000/api';

async function parseResponse(response) {
  const contentType = response.headers.get('content-type') || '';
  const payload = contentType.includes('application/json')
    ? await response.json()
    : await response.text();

  if (!response.ok) {
    let message =
      typeof payload === 'string'
        ? payload
        : payload?.message || payload?.error || 'Se ha producido un error en la petición';

    if (response.status === 401) {
      message = `401: ${message || 'No autorizado. Inicia sesión de nuevo.'}`;
    } else if (response.status === 403) {
      message = `403: ${message || 'No tienes permisos para esta acción.'}`;
    } else if (response.status >= 500) {
      message = `500: ${message || 'Error interno del servidor.'}`;
    }

    const error = new Error(message);
    error.status = response.status;
    error.payload = payload;
    throw error;
  }

  return payload;
}

export async function apiRequest(path, options = {}) {
  const { method = 'GET', token, body, headers = {} } = options;

  const requestHeaders = new Headers(headers);
  const config = { method, headers: requestHeaders };

  if (token) {
    requestHeaders.set('Authorization', `Bearer ${token}`);
  }

  if (body instanceof FormData) {
    config.body = body;
  } else if (body !== undefined) {
    requestHeaders.set('Content-Type', 'application/json');
    config.body = JSON.stringify(body);
  }

  const response = await fetch(`${API_BASE_URL}${path}`, config);
  return parseResponse(response);
}

export function getApiBaseUrl() {
  return API_BASE_URL;
}
