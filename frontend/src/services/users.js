import { apiRequest } from './api.js';

export function getUsers(token) {
  return apiRequest('/users', { token });
}

export function createUser(token, user) {
  return apiRequest('/users', {
    method: 'POST',
    token,
    body: user
  });
}

export function updateUser(token, id, user) {
  return apiRequest(`/users/${id}`, {
    method: 'PUT',
    token,
    body: user
  });
}

export function deleteUser(token, id) {
  return apiRequest(`/users/${id}`, {
    method: 'DELETE',
    token
  });
}
