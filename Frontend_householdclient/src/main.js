import { createApp } from 'vue'
import { createPinia } from 'pinia'
import App from './App.vue'
import { routes } from './Routers/router'





const app = createApp(App)
const pinia = createPinia()

app.use(routes)
app.use(pinia)
app.mount("#app")
