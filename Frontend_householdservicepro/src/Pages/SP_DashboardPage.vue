<template>
    <div class="load" v-if="PageLoad">

        <LoaderCom></LoaderCom>
    </div>
    <div class="service-dash" v-else>
        <SP_HeaderComponent></SP_HeaderComponent>
        <div class=" main-dash-sp">
            <div class="left-con">
                <div class="acc-con">
                    <div class="acc-det">
                        <h6>Mail : {{ mailId }}</h6>
                        <span>Name : {{ username }}</span>
                    </div>
                </div>
                <div class="det-acc">
                    <div class="personal-det">
                        <h5>Personal</h5>
                        <button class="btn btn-primary" @click="ActiveEdit()">{{ EditFlag ? 'Edit details' : 'Cancel'
                            }}</button>
                    </div>
                    <div class="form-floating mb-3">
                        <input :disabled="EditFlag" type="email" v-model="mailId" class="form-control"
                            id="floatingInput" placeholder="name@example.com">
                        <label for="floatingInput">Email address</label>
                    </div>
                    <div class="form-floating mb-3">
                        <input :disabled="EditFlag" type="text" v-model="username" class="form-control"
                            id="floatingInput" placeholder="name@example.com">
                        <label for="floatingInput">Username</label>
                    </div>
                    <div class="form-floating mb-3">
                        <input :disabled="EditFlag" type="text" v-model="mobile" class="form-control" id="floatingInput"
                            placeholder="name@example.com">
                        <label for="floatingInput">Mobile Number</label>
                    </div>
                    <div class="form-floating mb-3">
                        <input :disabled="EditFlag" type="text" v-model="expre" class="form-control" id="floatingInput"
                            placeholder="name@example.com">
                        <label for="floatingInput">Work Experiance (yrs)</label>
                    </div>
                    <div class="form-floating mb-3">
                        <input :disabled="EditFlag" type="text" v-model="price" class="form-control" id="floatingInput"
                            placeholder="name@example.com">
                        <label for="floatingInput">Price (rs)</label>
                    </div>

                    <div v-if="!EditFlag" class="btn btn-success" @click="UpdateProfile()">Submit the updates</div>
                </div>
                <div class="logout">
                    <button class="btn btn-danger" @click="LogoutClient()">Logout</button>
                </div>
            </div>
            <div class="container right-con">
                <div class="sp-left-con">
                    <SP_NumberTotalComponent navi="orders" :count="completedProject" titlecom="Number of Order"
                        :imglogo="Clipboard">
                    </SP_NumberTotalComponent>
                    <SP_NumberTotalComponent :count="totalPrice + '₹'" titlecom="Total Payment" :imglogo="paymentIcon">
                    </SP_NumberTotalComponent>
                </div>
                <div class="sp-right-con">
                    <div class="order-con container">
                        <div class="order-con-title">
                            <h6>SERVICE NEW ORDER'S</h6>
                        </div>
                        <div class="order-view">

                            <OrderViewListCom v-for="order of newServiceOrder" :key="order.oid" :orderid="order.oid"
                                :servicename="mainStore.LoginStatus.details.serviceitem"
                                :cusname="order.addid.clientname"
                                :add="`${order.addid.door}  ${order.addid.str}  ${order.addid.loc}  ${order.addid.city}`"
                                :mobile="order.addid.mobile" :land="order.addid.land" :date="order.od"
                                @accepted="AcceptOrder" :viewpoint="'req'">
                            </OrderViewListCom>


                        </div>
                    </div>
                </div>
            </div>
        </div>
    </div>
</template>
<script setup>
import SP_HeaderComponent from '@/components/SP_HeaderComponent.vue';
import SP_NumberTotalComponent from '@/components/SP_NumberTotalComponent.vue';
import { MAIN_HHM_STORE } from '@/Stores/HHMSERVICE';
import Clipboard from "../assets/clipboard.png";
import paymentIcon from "../assets/pay.png"
import { onBeforeMount, ref } from 'vue';
import LoaderCom from '@/components/LoaderCom.vue';
import { useRouter } from 'vue-router';
import OrderViewListCom from '@/components/OrderViewListCom.vue';
import axios from 'axios';


const mainStore = MAIN_HHM_STORE();
const loginCookie = document.cookie;
const PageLoad = ref(false);
const EditFlag = ref(true);
const username = ref("")
const mobile = ref("")
const mailId = ref("")
const price = ref("")
const expre = ref("")
const route = useRouter();
const newServiceOrder = ref([]);
const BACKURL = ref("http://localhost:5000");
const completedProject = ref(0);
const totalPrice = ref(0);


async function AcceptOrder(orderid) {
    axios.get(BACKURL.value + `/service/order/accept/${orderid}`).then((res) => {
        if (res.data === "updated") {
            const filvalue = newServiceOrder.value.filter(val => val.oid !== orderid);
            newServiceOrder.value = filvalue;
        } else {
            console.log("not updated")
        }
    }).catch(err => {
        console.log(err)
    })
}

async function UpdateProfile() {
    try {
        let dataupdate = { mail: mailId.value, name: username.value, mobile: mobile.value, exp: expre.value, price: price.value }
        axios.post(BACKURL.value + `/service/personal/edit/${mainStore.LoginStatus.details.id}`, dataupdate).then((res) => {

            if (res.data.status === "err") {
                console.log("err on updates personal details")
            } else {
                EditFlag.value = true
            }
        })
    }
    catch (err) {
        console.log(err)
    }
}

function ActiveEdit() {
    if (EditFlag.value) {
        EditFlag.value = false;
    } else {
        EditFlag.value = true;
    }
}

function delete_cookie(name) {
    document.cookie = name + '=; Path=/; Expires=Thu, 01 Jan 1970 00:00:01 GMT;';
}


function LogoutClient() {
    delete_cookie("HHMSERVICELOGINTOKEN");
    // mainStore.SETTERCLIENTLOGINSTATUS({ status: false, details: null, err: { status: false, message: null } });
    route.push("/")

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
            username.value = mainStore.LoginStatus.details.name
            mobile.value = mainStore.LoginStatus.details.mobile
            mailId.value = mainStore.LoginStatus.details.email
            price.value = mainStore.LoginStatus.details.expreprice[1]
            expre.value = mainStore.LoginStatus.details.expreprice[0]
            newServiceOrder.value = mainStore.Orders.filter(val => val.os === 'requested');
            completedProject.value = mainStore.Orders.filter(val => val.os === 'completed').length;
            totalPrice.value = completedProject.value * mainStore.LoginStatus.details.price;

        } else {
            route.push("/")
        }
    })
});




</script>


<style scoped>
.form-select {
    margin-top: 10px;
}

.ov {
    width: 90%;

}

.logout {
    position: absolute;
    bottom: 0.5rem;
}

.acc-con {
    display: flex;
    align-items: start;
}

.acc-det {
    margin-left: 5px;
}

.acc-ap {
    width: 5rem;
    height: 5rem;
    background-color: black;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
}

.service-dash {
    width: 100%;
    height: 100vh;
    background-color: rgb(26, 26, 26);
}

.left-con {
    width: 25%;
    height: 100%;
    background-color: rgb(41, 45, 45);
    border-top-right-radius: 30px;
    border-bottom-right-radius: 30px;
    padding: 20px 20px;
    position: relative;
}

.main-dash-sp {
    width: 100%;
    margin-top: 1rem;
    /* background-color: aqua; */
    height: 90vh;
    display: flex;
    align-items: start;
    justify-content: start;
    flex-direction: row;
}

.sp-left-con {
    display: flex;
    align-items: center;
    justify-content: center;
}

.sp-right-con {
    width: 100%;
    display: flex;
    align-items: center;
    justify-content: center;
    margin-top: 1rem;
}

.order-con-title {
    margin-top: 1.5rem;
    text-align: center;
    color: rgb(212, 212, 212);
    border-bottom: 2PX solid gray;
    padding-bottom: 20px;
}

.load {
    width: 100%;
    position: absolute;
    height: 100%;
    background-color: rgb(26, 26, 26);
    display: flex;
    align-items: center;
    justify-content: center;
}

.left-con {
    color: white;
}

.det-acc {
    margin-top: 1rem;
}

.det-acc .form-floating {
    color: black;
}

.personal-det {
    display: flex;
    align-items: center;
    flex-direction: row;
    justify-content: space-between;
    margin-bottom: 1rem;
}
</style>