import axios from './axios';

export function login(username, password) {
  return axios.post('/login', {
    username,
    password
  });
}

export function getMe() {
  return axios.get('/auth/me');
}
