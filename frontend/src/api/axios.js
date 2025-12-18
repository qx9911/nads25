import axios from "axios";

const api = axios.create({
    baseURL: "/api",
});

// 讀取 Token
function getAccessToken() {
    return localStorage.getItem("access_token");
}

function getRefreshToken() {
    return localStorage.getItem("refresh_token");
}

// 每次請求都附上 Authorization
api.interceptors.request.use((config) => {
    const token = getAccessToken();
    if (token) {
        config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
});

// 自動刷新 Token
api.interceptors.response.use(
    (res) => res,
    async (err) => {
        const original = err.config;

        if (err.response?.status === 401 && !original._retry) {
            original._retry = true;

            const refresh_token = getRefreshToken();
            if (!refresh_token) return Promise.reject(err);

            try {
                const res = await axios.post("/api/auth/refresh", {
                    refresh_token,
                });

                const newToken = res.data.access_token;
                localStorage.setItem("access_token", newToken);

                original.headers.Authorization = `Bearer ${newToken}`;
                return api(original);
            } catch (_e) {
                localStorage.clear();
                window.location.href = "/login";
                return Promise.reject(_e);
            }
        }

        return Promise.reject(err);
    }
);

export default api;
