import { defineStore } from "pinia";
import { getMe } from "../api/auth";

export const useAuthStore = defineStore("auth", {
    state: () => ({
        user: null,
        access_token: localStorage.getItem("access_token"),
        refresh_token: localStorage.getItem("refresh_token"),
    }),

    actions: {
        setLogin(data) {
            this.user = data.user;
            this.access_token = data.access_token;
            this.refresh_token = data.refresh_token;

            localStorage.setItem("access_token", data.access_token);
            localStorage.setItem("refresh_token", data.refresh_token);
            localStorage.setItem("user", JSON.stringify(data.user));
        },

        async loadUser() {
            if (!this.access_token) return;
            const res = await getMe();
            this.user = res.data;
        },

        logout() {
            this.user = null;
            localStorage.clear();
        }
    }
});
