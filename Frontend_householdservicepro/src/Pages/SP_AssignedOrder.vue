<template>
    <div class="load" v-if="PageLoad">
        <LoaderCom></LoaderCom>
    </div>
    <div class="order-assign-con" v-else>
        <SP_HeaderComponent :page="'profile'"></SP_HeaderComponent>
        <div class="asc">
            <div class="assign-ord">
                <div class="ass-title-con">
                    <h5>Assigned Orders</h5>
                </div>
                <OrderViewListCom v-for="order of assignedData" :key="order.oid" :orderid="order.oid"
                    :servicename="mainStore.LoginStatus.details.serviceitem" :cusname="order.addid.clientname"
                    :add="`${order.addid.door}  ${order.addid.str}  ${order.addid.loc}  ${order.addid.city}`"
                    :mobile="order.addid.mobile" :land="order.addid.land" :date="order.od" @completed="CompletedOrder"
                    :viewpoint="'ass'">
                </OrderViewListCom>
            </div>
            <div class="compli-ord">
                <div class="ass-title-con">
                    <h5>Completed Orders</h5>
                </div>
                <OrderViewListCom v-for="order of compiData" :key="order.oid" :orderid="order.oid"
                    :servicename="mainStore.LoginStatus.details.serviceitem" :cusname="order.addid.clientname"
                    :add="`${order.addid.door}  ${order.addid.str}  ${order.addid.loc}  ${order.addid.city}`"
                    :mobile="order.addid.mobile" :land="order.addid.land" :date="order.od" @completed="CompletedOrder"
                    :viewpoint="'completed'" :review="order.r" :rating="order.spr" @replysubmit="ServiceReplysumbit"
                    :reply="order.sprr">
                </OrderViewListCom>

            </div>
        </div>

    </div>
</template>

<script setup>
import SP_HeaderComponent from '@/components/SP_HeaderComponent.vue';
import OrderViewListCom from '@/components/OrderViewListCom.vue';
import { MAIN_HHM_STORE } from '@/Stores/HHMSERVICE';
import { useRouter } from 'vue-router';
import { onBeforeMount, ref } from 'vue';
import LoaderCom from '@/components/LoaderCom.vue';
import axios from 'axios';

const assignedData = ref([]);
const compiData = ref([]);
const mainStore = MAIN_HHM_STORE();
const PageLoad = ref(true);
const route = useRouter();
const BACKURL = ref("http://localhost:5000");

const loginCookie = document.cookie;


async function CompletedOrder(orderid) {
    axios.get(BACKURL.value + `/service/order/completed/${orderid}`).then((res) => {
        if (res.data === "updated") {
            const findvalue = assignedData.value.filter(val => val.oid === orderid);
            findvalue[0].os = "completed";
            const filvalue = assignedData.value.filter(val => val.oid !== orderid);
            assignedData.value = filvalue;
            compiData.value.push(findvalue[0]);
        } else {
            console.log("not updated")
        }
    }).catch(err => {
        console.log(err)
    })
}

async function ServiceReplysumbit(orderid, data) {
    try {
        axios.post(`http://localhost:5000/order/review/${orderid}`, data).catch(err => {
            console.log(err.message)
        })

    }
    catch (err) {
        console.log(err.message)
    }
}


const ServiceLoginStatus = new Promise((resolve, reject) => {
    mainStore.GETSERVICEDETAILSTATUS(loginCookie).then((res) => {
        if (res === "valid") {
            mainStore.GETUSERDETAILS(mainStore.userId).then((ress) => {
                if (ress === "done") {
                    setTimeout(() => {
                        resolve("success")
                    }, 1000)
                }

            });

        } else {
            resolve("insuccess")
            route.push("/")
        }
    }).catch((res) => {
        if (res) {
            reject("insuccess")
            route.push("/")
        }
    });
})

onBeforeMount(() => {
    ServiceLoginStatus.then((res) => {
        if (res === "success") {
            PageLoad.value = false
            assignedData.value = mainStore.Orders.filter(val => val.os === 'assigned');
            compiData.value = mainStore.Orders.filter(val => val.os === 'completed');
        } else {
            route.push("/")
        }
    })
});


</script>


<style scoped>
.load {
    width: 100%;
    position: absolute;
    height: 100%;
    background-color: rgb(26, 26, 26);
    display: flex;
    align-items: center;
    justify-content: center;
}

.order-assign-con {
    width: 100%;
    background-color: rgb(26, 26, 26);
    height: 100vh;
}

.asc {
    width: 100%;
    /* background-color: aqua; */
    padding: 10px;
    display: flex;
    align-items: start;

}

.assign-ord,
.compli-ord {
    width: 50%;
    padding: 5px;
    display: flex;
    align-items: center;
    flex-direction: column;
    justify-content: start;
    height: 90vh;
    /* background-color: aqua; */
    overflow-y: scroll;
}

.ass-title-con {
    color: white;
    padding-bottom: .5rem;
    border-bottom: 1px solid gray;
    width: 80%;
    text-align: center;
    margin-bottom: 1rem;
}
</style>