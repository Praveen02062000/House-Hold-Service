<template>
    <div class="cop-con">
        <clientheaderCom></clientheaderCom>
        <div class="cop-main">
            <div class="load" v-if="pageLoad">
                <LoaderPageCom></LoaderPageCom>
            </div>
            <div v-else class="container main-cop-con">
                <!-- !mainStore.ClientOrders.orders.length -->
                <div v-if="mainStore.ClientOrders.orders.length === 0" class="no-order-con">
                    <img class="noo-or" src="../assets/noo.png" />
                    <h5>No orders founded</h5>
                </div>
                <div v-else>
                    <div class="order-title">
                        <h3>Orders</h3>
                    </div>
                    <div class="order-body">
                        <div class="alert alert-light order-con" v-for="order of mainStore.ClientOrders.orders"
                            :key="order.oid">
                            <div class="o-top">
                                <div class="o-img">
                                    <img class="order-img" :src="ImgFinderSrc(order.spid.service)">
                                </div>
                                <div class="o-det">
                                    <div class="ser-det">
                                        <div class="ser-name">
                                            <h6>{{ order.spid.service }}</h6>
                                        </div>
                                        <div class="ser-res">
                                            <span :class="SpanAction(order.os)">
                                                {{ order.os }}
                                            </span>
                                            <span v-if="order.os === 'completed'">Completed Date : {{ order.ocd
                                                }}</span>
                                        </div>
                                    </div>
                                    <div class="sp-det">
                                        <p>Service professional Name : {{ order.spid.spname }}</p>
                                        <p>Service Professional Mail : {{ order.spid.spmail }}</p>
                                        <p>Service Professional Mobile : {{ order.spid.spmobile }}</p>
                                    </div>
                                </div>
                            </div>
                            <div class="o-btm">
                                <p>Customer Details:</p>
                                <div class="oo-btm">
                                    <span>Name : {{ order.addid.clientname }}</span>
                                    <span>Mobile : {{ order.addid.mobile }}</span>
                                    <span>Address : {{ order.addid.door }} {{ order.addid.str }} {{ order.addid.loc }}
                                        {{ order.addid.city }}</span>
                                    <span>Landmark : {{ order.addid.land }}</span>
                                </div>
                            </div>
                            <div class="o-ctm" v-if="order.os === 'completed'">
                                <ReviewCom :orderid="order.oid" :reply="order.sprr" :review="order.r"
                                    :rating="order.spr"></ReviewCom>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </div>
</template>


<script setup>
import clientheaderCom from '@/components/clientheaderCom.vue';
import LoaderPageCom from '@/components/LoaderPageCom.vue';
import ReviewCom from '@/components/ReviewCom.vue';
import { MAIN_HHM_STORE } from '@/Store/HHMStore';
import { onBeforeMount, ref } from 'vue';

let pageLoad = ref(true)


const mainStore = MAIN_HHM_STORE()


function SpanAction(action) {
    if (action === "requested") {
        return "req-span"
    } else if (action === "completed") {
        return "con-span"
    }
    else if (action === "assigned") {
        return "ass-span"
    }
}

const ClientLoginCheckPromise = new Promise((res, rej) => {
    try {
        mainStore.CHECKCLIENTLOGINSTATUS(document.cookie);
        setTimeout(() => {
            mainStore.CLIENTADDRESSVIEW(mainStore.ClientLoginStatus.details);
            res("success")
        }, 2000)
    }
    catch (err) {
        rej(err)
    }
})

function ImgFinderSrc(service) {
    const find = mainStore.getAllServiceItem.filter((val) => {
        return val.name == service
    })
    if (find) {
        return find[0].img
    }
}




onBeforeMount(() => {
    if (mainStore.ClientLoginStatus.details === null) {
        ClientLoginCheckPromise.then((res) => {
            if (res === "success") {
                mainStore.GETORDERSDATA(mainStore.ClientLoginStatus.details);
                setTimeout(() => {
                    pageLoad.value = false;

                }, 4000)

            }
        }).catch((res) => {
            console.log(res)
        })

    } else {
        mainStore.GETORDERSDATA(mainStore.ClientLoginStatus.details);
        pageLoad.value = false;
    }

})

</script>
<style scoped>
.no-order-con {
    display: flex;
    align-items: center;
    flex-direction: column;
    justify-content: center;
    margin-top: 5rem;
}

.noo-or {
    width: 300px;
}

.ser-res {
    display: flex;
    flex-direction: column;
}

.ser-res span:nth-child(2) {
    font-size: 13px;
    font-weight: 500;
}

.order-body {
    background-color: rgba(0, 255, 255, 0);
    height: 83vh;
    overflow-y: scroll;
    padding: 5px;
}

.order-title {
    width: 70%;
    margin: 20px auto;
    text-transform: uppercase;
}

.order-con {
    border: 1px solid lightgray;
    width: 70%;
    margin: 10px auto;
}

.o-btm p {
    font-weight: 600;
}

.oo-btm {
    display: flex;
    flex-direction: column;
    position: relative;
    bottom: 10px;
}

.oo-btm span {
    font-size: 13px;
}

.order-img {
    width: 100px;
}

.o-top {
    display: flex;
    align-items: start;
    border-bottom: 1px solid lightgray;
    padding-bottom: 5px;

}

.o-det {
    margin-left: 20px;
    display: flex;
    width: 80%;
    flex-direction: column;
}

.ser-det {
    display: flex;
    align-items: center;
    justify-content: space-between;
    width: 100%;
}

.req-span {
    color: green;
    font-weight: 700;
}

.con-span {
    color: rgb(0, 88, 252);
    font-weight: 700;
}

.ass-span {
    color: orange;
    font-weight: 700;
}

.sp-det {
    line-height: 5px;
    margin-top: 10px;

}

.sp-det p {
    font-size: 14px;
    color: rgb(162, 162, 162);
}
</style>