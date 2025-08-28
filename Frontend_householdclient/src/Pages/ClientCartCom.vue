<template>
    <div class="client-cart-page">
        <ClientheaderCom></ClientheaderCom>
        <MorquesCom
            offer="First order will get 300₹ cashback!, Payment through upi or netbanking will get 20% offer for Cleaning service">
        </MorquesCom>
        <div class="container main-cart">
            <div class="container cart-head">
                <div class="left-cart-head">
                    <h3>Service Cart</h3>
                </div>
                <div class="right-cart-head">
                    <RouterLink to="/"><span>Home</span></RouterLink>/<span>Cart</span>
                </div>
            </div>
            <div class="container cart-body">
                <div class="loader" v-if="CARTSTORE.cartdata.load">
                    <LoaderPageCom></LoaderPageCom>
                </div>
                <div v-else>
                    <div class="left-cart-body">
                        <div class="empty-cart-item-con" v-if="CARTSTORE.cartdata.data.length === 0">
                            <img src="../assets/Ecart.png" class="empty-cart-icon" />
                            <h3>Service is Empty</h3>
                        </div>
                        <div v-else class="container cart-main-body">
                            <div class="cart-left-body">
                                <CartItemCom v-for="x of getCartData" :name="x.servicename" :key="x.id"
                                    :cartitemid="x.id" :servicetype="x.servicetype" :serviceprice="x.serviceprice"
                                    :serviceId="x.serviceId" :servicemail="x.servicemail" type="cart">
                                </CartItemCom>
                            </div>
                            <div class="price-details-con">
                                <div class="pdc-head">
                                    <h6>Payment Details</h6>
                                </div>
                                <div class="bill-list">
                                    <div class="bl-item" v-for="x of getCartData" :key="x.id">
                                        <span>{{ x.servicetype }}</span>
                                        <span>{{ x.serviceprice }}₹</span>
                                    </div>
                                </div>
                                <div class="t-pay">
                                    <span>Total Price</span>
                                    <span>{{ CARTSTORE.getTotalPrice }}₹</span>
                                </div>

                                <div class="t-bill">
                                    <button class="btn btn-warning" @click="BuyService()">Order the Service</button>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </div>

    </div>
</template>

<script setup>
import CartItemCom from '@/components/CartItemCom.vue';
import ClientheaderCom from '@/components/clientheaderCom.vue';
import LoaderPageCom from '@/components/LoaderPageCom.vue';
import MorquesCom from '@/components/MorquesCom.vue';
import { CartStore, MAIN_HHM_STORE } from '@/Store/HHMStore';
import { storeToRefs } from "pinia";
import { onBeforeMount } from 'vue';
import { useRouter } from 'vue-router';



const CARTSTORE = CartStore();
const mainStore = MAIN_HHM_STORE()
const { getCartData } = storeToRefs(CARTSTORE);
const router = useRouter();



const ClientLoginCheckPromise = new Promise((res, rej) => {
    try {
        let clientlogincheck = mainStore.CHECKCLIENTLOGINSTATUS(document.cookie);
        clientlogincheck.then((ress) => {
            if (ress === "valid") {
                setTimeout(() => {
                    res("success")
                }, 1000)
            } else {
                setTimeout(() => {
                    res("insuccess")
                }, 1000)
            }
        })

    }
    catch (err) {
        rej(err)
    }
})

function BuyService() {
    router.push(`/client/payment`)
}


onBeforeMount(() => {
    if (mainStore.ClientLoginStatus.details === null) {
        ClientLoginCheckPromise.then((res) => {
            if (res === "success") {
                CARTSTORE.GETCARTDATA(mainStore.ClientLoginStatus.details);
            } else {
                router.push("/")
            }
        }).catch((res) => {
            console.log(res)
        })

    } else {
        CARTSTORE.GETCARTDATA(mainStore.ClientLoginStatus.details);
    }


})





</script>

<style scoped>
.loader {
    width: 100%;

}

.client-cart-page,
.main-cart {
    width: 100%;
}

.main-cart {
    margin-top: 2rem;
}

.cart-head {
    display: flex;
    width: 90%;
    align-items: center;
    justify-content: space-between;
    padding-bottom: 20px;
    border-bottom: 2px solid orange;

}

.right-cart-head {
    width: 10%;
    align-items: center;
    justify-content: space-evenly;
    display: flex;

}

.right-cart-head a {
    text-decoration: none;
    color: black;
}

.right-cart-head span {
    text-decoration: none;
    color: black;
}

.empty-cart-icon {
    width: 300px;
}

.empty-cart-item-con {
    display: flex;
    align-items: center;
    justify-content: center;
    flex-direction: column;
    margin-top: 4rem;
}

.empty-cart-item-con h3 {
    font-size: 25px;
    font-weight: 600;
    margin-top: 3rem;
    color: rgb(169, 169, 169);
}

.cart-main-body {
    /* background-color: aqua; */
    width: 90%;
    margin-top: 1rem;
    display: flex;
    align-items: start;
    flex-direction: row;
}

.cart-left-body {
    width: 65%;
    height: 60vh;
    padding: 5px;

}

.price-details-con {
    width: 35%;
    /* height:50vh; */
    /* background-color: aqua; */
    padding: 10px;
    padding-left: 30px;
}

.bill-list {
    width: 70%;
    margin-top: 1rem;
    padding-left: 10px;
}

.bill-list div {
    display: flex;
    align-items: center;
    justify-content: space-between;
    font-size: 15px;
    margin-top: 1rem;
}

.t-pay {
    padding: 10px;
    margin-top: 1rem;
    display: flex;
    align-items: center;
    justify-content: space-between;
    width: 70%;
    font-size: 18px;
    font-weight: 700;
}

.t-bill {
    width: 100%;
    margin-top: 2rem;
}

.t-bill button {
    width: 100%;
}
</style>