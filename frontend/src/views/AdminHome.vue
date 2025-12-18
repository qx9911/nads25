<template>
  <div>
    <h1>Admin Home</h1>
    <p>歡迎，管理員 {{ user?.name }}</p>

    <nav>
      <router-link to="/users">使用者管理</router-link>
    </nav>
  </div>
</template>

<script setup>
import { useAuthStore } from "../store/auth";
const auth = useAuthStore();
const user = auth.user;
</script>

<style>
h1 {
  margin-bottom: 10px;
}
nav a {
  margin-right: 15px;
  color: blue;
  text-decoration: underline;
}
</style>
