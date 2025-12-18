<template>
  <div class="login-container">
    <h2>NADS25 Login</h2>

    <input
      v-model="username"
      placeholder="Username"
    />

    <input
      v-model="password"
      type="password"
      placeholder="Password"
    />

    <button @click="doLogin">登入</button>

    <p v-if="error" style="color:red">
      {{ error }}
    </p>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { login } from '../api/auth'
import { useAuthStore } from '../stores/auth'

const username = ref('')
const password = ref('')
const error = ref('')

const router = useRouter()
const auth = useAuthStore()

async function doLogin () {
  error.value = ''

  try {
    const res = await login(username.value, password.value)
    auth.setLogin(res.data)

    // 依角色導向
    if (auth.user.role === 'admin') {
      router.push('/admin')
    } else {
      router.push('/home')
    }
  } catch (e) {
    error.value = '登入失敗'
  }
}
</script>

<style scoped>
.login-container {
  width: 300px;
  margin: 80px auto;
  text-align: center;
}
</style>
