<template>
  <div>
    <h1>User Home</h1>
    <p>歡迎，{{ user?.name }}</p>
  </div>
</template>

<script setup>
import { useAuthStore } from "../store/auth";
const auth = useAuthStore();
const user = auth.user;
</script>
