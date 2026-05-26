import axios from 'axios'

const api = axios.create({
  baseURL: 'http://localhost:8000',
  timeout: 10000,
})

export function get_lenses() {
  return api.get('/lenses')
}

export function create_lens(data) {
  return api.post('/lenses', data)
}

export function delete_lens(id) {
  return api.delete(`/lenses/${id}`)
}
