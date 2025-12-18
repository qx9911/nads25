import { createRouter, createWebHistory } from "vue-router";
import Login from "../views/Login.vue";
import AdminHome from "../views/AdminHome.vue";
import UserHome from "../views/UserHome.vue";
import GuestHome from "../views/GuestHome.vue";
import { useAuthStore } from "../store/auth";

const routes = [
    { path: "/login", component: Login },

    { path: "/admin", component: AdminHome, meta: { role: "admin" } },
    { path: "/home", component: UserHome, meta: { role: "user" } },
    { path: "/guest", component: GuestHome, meta: { role: "guest" } },
];

const router = createRouter({
    history: createWebHistory(),
    routes,
});

// RBAC 角色保護
router.beforeEach(async (to) => {
    const auth = useAuthStore();

    if (!auth.user && to.path !== "/login") {
        await auth.loadUser();
    }

    if (!auth.user && to.path !== "/login") {
        return "/login";
    }

    if (to.meta.role && auth.user.role !== to.meta.role) {
        return "/login";
    }
});

export default router;
