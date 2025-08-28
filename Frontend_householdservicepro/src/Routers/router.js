import { createWebHistory, createRouter } from "vue-router";
import SP_RegisterView from "@/Pages/SP_RegisterView.vue";
import SP_LoginCom from "@/Pages/SP_LoginCom.vue";
import SP_DashboardPage from "@/Pages/SP_DashboardPage.vue";
import SP_AnalyticsPage from "@/Pages/SP_AnalyticsPage.vue";
import SP_AssignedOrder from "@/Pages/SP_AssignedOrder.vue";




export const routes = createRouter({
    history: createWebHistory(),
    routes: [
        {
            path: "/service/register",
            name: "ServiceRegister",
            component: SP_RegisterView
        },
        {
            path: "/",
            name: "ServiceLogin",
            component: SP_LoginCom
        },
        {
            path: "/service/dashboard",
            name: "ServiceDashboard",
            component: SP_DashboardPage
        },
        {
            path: "/sp/analytics",
            name: 'ServiceAnalytics',
            component: SP_AnalyticsPage
        },
        {
            path: "/sp/order-assigned",
            name: "AssignedOrders",
            component: SP_AssignedOrder
        }
    ],
    linkActiveClass: 'active'
});