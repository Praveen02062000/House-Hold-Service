<template>
    <!-- main client header component -->
    <div class="main-header">
        <div class="container app-head-con-mb">
            <div class="menu-logo">
                <span class="material-symbols-outlined">
                    menu
                </span>
            </div>
            <div class="logo-title">
                <h3>House Hold Service</h3>
            </div>
        </div>
        <div class="container-xxl app-head-con">
            <div class="left-head-con">
                <div class="left-head-title">
                    <div class="logo-d" @click="NaviagtePage('/')">
                        <img class="logo-img-d" src="../assets/mainlogo2.png" alt="main-logo" />
                    </div>
                    <div class="logo-title-d">
                        <h4>House Hold Service</h4>
                    </div>
                </div>
                <div class="left-head-act">
                    <div v-if="!mainStore.getLoginStatus" class="left-login-btn">
                        <button class="btn btn-warning" @click="NaviagtePage('/client/login')">Login</button>
                    </div>
                    <div v-else class="left-acc-btn">
                        <button class="btn btn-warning" @click="AccountmenuHandle">
                            <span class="material-symbols-outlined">
                                person
                            </span>
                            My Account
                        </button>
                    </div>
                    <div v-if="mainStore.getLoginStatus && accountDropFlag" @mouseleave="AccountmenuHandle"
                        class="menu-dropdown">
                        <div class="acc-menu-item">
                            <div class="profile" @click="NaviagtePage('/profile')">
                                <span class="material-symbols-outlined">
                                    person
                                </span>
                                <span>My Profile</span>
                            </div>
                            <div class="order" @click="OrdersPage('/client/order')">
                                <span class="material-symbols-outlined">
                                    shopping_bag
                                </span>
                                <span>My Order</span>
                            </div>
                            <div @click="LogoutClient()" class="logout">
                                <span class="material-symbols-outlined">
                                    logout
                                </span>
                                <span>Logout</span>
                            </div>
                        </div>
                    </div>

                </div>
            </div>
            <div class="right-head-con">
                <div class="right-search-con">
                    <div class="rt-search-frames" @click="NaviagtePage('/service/search')">
                        <span class="material-symbols-outlined">
                            search
                        </span>
                        <input placeholder="search" />
                    </div>
                </div>
                <div class="right-cart-con" @click="CheckLoginCart('/store/cart')">
                    <span class="material-symbols-outlined">
                        garden_cart
                    </span>
                    <div class="shop-cart-count">
                        <h6>{{ CARTSTORE.getCartCount }}</h6>
                    </div>
                </div>

                <div class="right-loca-con">
                    <button class="btn btn-warning" @click="GetLocationBackEnd()">
                        {{ mainStore.ClientLocation.loc === null ? "Location" : mainStore.ClientLocation.loc }}
                        <span class="material-symbols-outlined">
                            arrow_drop_down
                        </span>
                    </button>
                    <div class="location-drop" v-if="LocationDropDown">
                        <div class="location-search">
                            <div class="rt-search-frames rt-search-frame2">
                                <span class="material-symbols-outlined">
                                    search
                                </span>
                                <input v-model="locationvalue" placeholder="Search City" />
                            </div>
                        </div>
                        <div class="location-con">
                            <div v-for="x of SearchLocation" :key="SearchLocation.indexOf(x)"
                                @click="locationsetter(x)">
                                <span>{{ x }}</span>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </div>

    </div>

    <!-- ---------------------------- -->

</template>

<script setup>
import { MAIN_HHM_STORE, CartStore } from '@/Store/HHMStore';
import { useRouter } from "vue-router"
import { ref, onBeforeMount, computed } from "vue";

const accountDropFlag = ref(false)
const mainStore = MAIN_HHM_STORE();
const CARTSTORE = CartStore()
const NavigateRoute = useRouter();
const LocationDropDown = ref(false);
let locationlist = ref([]);
let locationvalue = ref("");


const SearchLocation = computed(() => {
    let word = locationvalue.value.toLowerCase();
    if (word.length > 0) {
        let final = locationlist.value.filter((val) => {
            let value = val.slice(0, word.length).toLowerCase();
            if (value === word) {
                return val;
            }
        })
        return final
    } else {
        return locationlist.value;
    }
})

function locationsetter(x) {
    mainStore.SETCLIENTLOCATION(x)
    LocationDropDown.value = false;
}


function NaviagtePage(url) {
    NavigateRoute.push(url);
}

function GetLocationBackEnd() {
    if (LocationDropDown.value) {
        LocationDropDown.value = false;
    } else {
        mainStore.GETLOCATIONSDATA()
        LocationDropDown.value = true;
        locationlist.value = mainStore.getCitiesdata
    }


}

function OrdersPage(url) {
    mainStore.GETORDERSDATA(mainStore.ClientLoginStatus.details)
    NaviagtePage(url)
}



function CheckLoginCart() {
    if (!mainStore.getLoginStatus) {
        NaviagtePage("/client/login")
    } else {
        NaviagtePage("/store/cart")
    }
}

// accessors
function AccountmenuHandle() {
    if (accountDropFlag.value) {
        accountDropFlag.value = false;
        return
    }
    accountDropFlag.value = true;
    return
}

function delete_cookie(name) {
    document.cookie = name + '=; Path=/; Expires=Thu, 01 Jan 1970 00:00:01 GMT;';
}


function LogoutClient() {
    delete_cookie("HHMCLIENTLOGIN");
    mainStore.SETTERCLIENTLOGINSTATUS({ status: false, details: null, err: { status: false, message: null } });
    NaviagtePage("/client/login")

}

const ClientLoginCheckPromise = new Promise((res, rej) => {
    try {
        mainStore.CHECKCLIENTLOGINSTATUS(document.cookie);
        setTimeout(() => {
            res("success")
        }, 500)
    }
    catch (err) {
        rej(err)
    }
})
onBeforeMount(() => {
    if (document.cookie !== "") {
        ClientLoginCheckPromise.then(() => {
            mainStore.SETCLIENTLOCATION()
        })

    } else {
        mainStore.SETTERCLIENTLOGINSTATUS({ status: false, details: null, err: { status: false, message: null } })
    }
})




</script>

<style scoped>
.location-drop {
    width: 20rem;
    height: 30rem;
    background-color: rgb(255, 255, 255);
    box-shadow: 0px 5px 10px gray;
    padding: 10px;
    border-radius: 10px;
    position: absolute;
    top: 3rem;
    z-index: 100;
}

.location-search {
    width: 100%;
}

:root {
    --font: "Jost", sans-serif;
}

/* main -header style */
.main-header {
    height: 4rem;
    display: flex;
    align-items: center;
    width: 100%;
}

.app-head-con-mb {
    display: none;
}

.app-head-con {
    display: flex;
    align-items: center;
}

/* -------------------------------- */


/* left-con */
.left-head-con {
    width: 40%;
}

.right-head-con {
    display: flex;
    align-items: center;
    width: 60%;
    justify-content: end;
    /* background-color: aqua; */
}

.left-head-con {
    display: flex;
    align-items: center;
}

.left-head-title {
    display: flex;
    align-items: center
}

.logo-title-d h4 {
    font-family: var(--font);
    font-size: 19px;
    font-weight: 400;
}

.left-head-act {
    margin-left: 20px;
    position: relative;
    height: 4rem;
    display: flex;
    align-items: center;
}

.menu-dropdown {
    width: 13rem;
    padding: 15px 10px;
    background-color: rgb(255, 255, 255);
    position: absolute;
    top: 3.5rem;
    border-radius: 10px;
    border-top: 5px solid orange;
    z-index: 100;
    box-shadow: 0px 0px 10px rgb(229, 229, 229);
}


.left-acc-btn button {
    display: flex;
    align-items: center;
    outline: none;
}

.left-acc-btn button {
    border-style: none;
    outline: none;
}

.acc-menu-item {
    margin: 5px;
}

.acc-menu-item div {
    height: 45px;
    margin: 4px;
    display: flex;
    align-items: center;
    border-radius: 4px;
    padding-left: 10px;
    cursor: pointer;
}

.acc-menu-item div:hover {
    background-color: lightgoldenrodyellow;
}

/* -----------------------------------------------*/


/* right container  */

.rt-search-frames {
    width: 250px;
    display: flex;
    height: 40px;
    padding: 5px;
    padding-left: 10px;
    border-radius: 10px;
    border: 1px solid rgb(255, 215, 141);
    align-items: center;
}

.rt-search-frames span {
    color: orange;
    font-size: 20px;
}

.rt-search-frames input {
    background-color: transparent;
    outline: none;
    border-style: none;
    margin-right: 10px;
    padding-left: 20px;
    font-size: 16px;
}

.right-nav-con {
    margin-left: 20px;
}

.right-nav-con a {
    text-decoration: none;
    color: black;
    margin-left: 20px;
    font-size: 16px;
    font-weight: 600;
}

.right-nav-con a:hover {
    color: orange;
}

.right-cart-con {
    display: flex;
    align-items: center;
    margin-left: 3rem;
    cursor: pointer;
}

.right-loca-con {
    margin: 1rem;
}

.right-loca-con button {
    display: flex;
    align-items: center;
}

/* ---------------------------------------------- */

/* logo con & logo title */
.logo-img-d {
    width: 80px;
}

/* ------------ */

.rt-search-frame2 {
    width: 100%;
}

.location-con {
    width: 100%;
    height: 25rem;
    margin-top: 1rem;
    padding: 5px;
    padding-left: 10px;
    overflow-y: scroll;
    /* background-color: aqua */
}

.location-con div {

    margin: 5px auto;
    padding: 10px 10px;
    font-size: 14px;
}

.location-con div:hover {
    background-color: rgb(255, 245, 226);
    cursor: pointer;
}

/* for mobile and tab */

@media only screen and (min-width:200px) and (max-width:1000px) {
    .app-head-con-mb {
        display: flex;
    }

    .app-head-con {
        display: none;
    }
}
</style>