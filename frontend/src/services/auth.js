import { apiRequest } from './api.js';

export function login(credentials) {
  return apiRequest('/login', {
    method: 'POST',
    body: credentials
  });
}

export function register(data) {
  return apiRequest('/register', {
    method: 'POST',
    body: data
  });
}
