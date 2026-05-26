<template>
  <div id="app">
    <nav class="navbar">
      <h1>尼康镜头管理系统</h1>
    </nav>

    <main class="main-container">
      <div class="page-header">
        <h2>镜头列表（共 {{ lenses.length }} 个）</h2>
        <button class="btn btn-primary" @click="show_form = !show_form">
          {{ show_form ? '收起表单' : '添加镜头' }}
        </button>
      </div>

      <div v-if="loading" class="state-message">加载中</div>

      <div v-else-if="error" class="state-message error">
        {{ error }}
        <br>
        <button class="btn btn-primary" @click="fetch_lenses">重试</button>
      </div>

      <template v-else>
        <div v-if="show_form" class="form-card">
          <h3>添加新镜头</h3>
          <form @submit.prevent="add_lens">
            <div class="form-group">
              <label>名称 <span class="required">*</span></label>
              <input v-model="new_lens.name" class="form-input" placeholder="例如：NIKKOR Z 50mm f/1.8 S" required>
            </div>

            <div class="form-group">
              <label>厂商 <span class="required">*</span></label>
              <input v-model="new_lens.manufacturer" class="form-input" placeholder="例如：Nikon" required>
            </div>

            <div class="form-group">
              <label>焦距</label>
              <input v-model="new_lens.focal_length" class="form-input" placeholder="例如：50mm">
            </div>

            <div class="form-group">
              <label>价格</label>
              <input v-model.number="new_lens.price" type="number" class="form-input" placeholder="例如：4999">
            </div>

            <div v-if="submit_error" class="submit-error">{{ submit_error }}</div>

            <div class="form-actions">
              <button type="submit" class="btn btn-primary" :disabled="submitting">
                {{ submitting ? '提交中...' : '确认添加' }}
              </button>
              <button type="button" class="btn btn-secondary" @click="reset_form">重置</button>
            </div>
          </form>
        </div>

        <div v-if="lenses.length === 0" class="state-message">
        </div>
        <table v-else class="lens-table">
          <thead>
            <tr>
              <th>ID</th>
              <th>名称</th>
              <th>厂商</th>
              <th>焦距</th>
              <th>价格</th>
              <th>操作</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="lens in lenses" :key="lens.id">
              <td>{{ lens.id }}</td>
              <td>{{ lens.name }}</td>
              <td>{{ lens.manufacturer }}</td>
              <td>{{ lens.focal_length || '-' }}</td>
              <td>{{ lens.price ? '¥' + lens.price : '-' }}</td>
              <td>
                <button class="btn btn-danger btn-sm" @click="delete_lens(lens.id)">删除</button>
              </td>
            </tr>
          </tbody>
        </table>
      </template>
    </main>
  </div>
</template>

<script>
import { get_lenses, create_lens, delete_lens } from './api/lenses.js'

export default {
  name: 'App',

  data() {
    return {
      lenses: [],
      loading: false,
      error: '',
      show_form: false,
      submitting: false,
      submit_error: '',
      new_lens: {
        name: '',
        manufacturer: '',
        focal_length: '',
        price: null,
      },
    }
  },

  mounted() {
    this.fetch_lenses()
  },

  methods: {
    async fetch_lenses() {
      this.loading = true
      this.error = ''
      try {
        const res = await get_lenses()
        this.lenses = res.data
      } catch (err) {
        this.error = '获取数据失败：' + (err.response?.data?.detail || err.message)
      } finally {
        this.loading = false
      }
    },

    async add_lens() {
      if (!this.new_lens.name.trim() || !this.new_lens.manufacturer.trim()) {
        this.submit_error = '名称和厂商为必填项'
        return
      }
      this.submitting = true
      this.submit_error = ''
      try {
        const res = await create_lens(this.new_lens)
        this.lenses.unshift(res.data)
        this.reset_form()
      } catch (err) {
        this.submit_error = '添加失败：' + (err.response?.data?.detail || err.message)
      } finally {
        this.submitting = false
      }
    },

    async delete_lens(id) {
      if (!confirm('确定删除')) return
      try {
        await delete_lens(id)
        this.lenses = this.lenses.filter(lens => lens.id !== id)
      } catch (err) {
        alert('删除失败：' + (err.response?.data?.detail || err.message))
      }
    },

    reset_form() {
      this.new_lens = { name: '', manufacturer: '', focal_length: '', price: null }
      this.submit_error = ''
    },
  },
}
</script>

<style>
* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

body {
  font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
  background: #f5f5f5;
  color: #333;
}

.navbar {
  background: #000000;
  color: #fff;
  padding: 0 24px;
  height: 56px;
  display: flex;
  align-items: center;
}

.navbar h1 {
  font-size: 18px;
  font-weight: 600;
}

.main-container {
  max-width: 960px;
  margin: 0 auto;
  padding: 24px;
}

.page-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 20px;
}

.page-header h2 {
  font-size: 20px;
  font-weight: 600;
}

.btn {
  display: inline-block;
  padding: 8px 16px;
  border: none;
  border-radius: 4px;
  font-size: 14px;
  cursor: pointer;
  transition: background 0.2s;
}

.btn:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

.btn-primary {
  background: #f3c402;
  color: #fff;
}
.btn-primary:hover:not(:disabled) {
  background: #f3c402;
}

.btn-secondary {
  background: #95a5a6;
  color: #fff;
}
.btn-secondary:hover:not(:disabled) {
  background: #7f8c8d;
}

.btn-danger {
  background: #e74c3c;
  color: #fff;
}
.btn-danger:hover:not(:disabled) {
  background: #c0392b;
}

.btn-sm {
  padding: 4px 10px;
  font-size: 12px;
}

.state-message {
  text-align: center;
  padding: 60px 0;
  color: #7f8c8d;
  font-size: 16px;
  background: #fff;
  border-radius: 6px;
  box-shadow: 0 1px 3px rgba(0,0,0,0.1);
}

.state-message.error {
  color: #e74c3c;
}

.state-message .btn {
  margin-top: 12px;
}

.form-card {
  background: #fff;
  border-radius: 6px;
  box-shadow: 0 1px 3px rgba(0,0,0,0.1);
  padding: 24px;
  max-width: 500px;
  margin-bottom: 24px;
}

.form-card h3 {
  margin-bottom: 16px;
  font-size: 16px;
}

.form-group {
  margin-bottom: 14px;
}

.form-group label {
  display: block;
  margin-bottom: 4px;
  font-size: 14px;
  font-weight: 500;
}

.required {
  color: #e74c3c;
}

.form-input {
  width: 100%;
  padding: 8px 12px;
  border: 1px solid #ddd;
  border-radius: 4px;
  font-size: 14px;
}
.form-input:focus {
  outline: none;
  border-color: #f3c402;
}

.form-actions {
  display: flex;
  gap: 10px;
  margin-top: 16px;
}

.submit-error {
  color: #e74c3c;
  font-size: 13px;
  margin-bottom: 8px;
}

.lens-table {
  width: 100%;
  border-collapse: collapse;
  background: #fff;
  border-radius: 6px;
  overflow: hidden;
  box-shadow: 0 1px 3px rgba(0,0,0,0.1);
}

.lens-table th,
.lens-table td {
  padding: 12px 16px;
  text-align: left;
  border-bottom: 1px solid #ecf0f1;
  font-size: 14px;
}

.lens-table th {
  background: #fafafa;
  font-weight: 600;
  color: #555;
}

.lens-table tbody tr:hover {
  background: #f8f9fa;
}
</style>
