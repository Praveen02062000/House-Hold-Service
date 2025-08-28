<template>
    <div class="cart-item-con">
        <div class="cart-i-top">
            <div class="cit-left">
                <h6>SERVICE {{ props.servicetype }}</h6>
            </div>
            <div class="cit-right">
                <p>{{ props.name }}</p>
                <span>{{ props.servicemail }}</span>
            </div>
        </div>
        <div class="cib">
            <div class="cib-left">
                <h6>Price {{ props.serviceprice }}₹</h6>
            </div>
            <div class="cib-right" v-if="props.type === 'cart'">
                <button @click="DeleteFun(props.cartitemid,mainStore.ClientLoginStatus.details)" class="btn btn-danger">Delete</button>
            </div>
        </div>
    </div>
</template>

<script setup>
import { defineProps } from 'vue';
import { CartStore,MAIN_HHM_STORE } from '@/Store/HHMStore';


const props = defineProps(["name","type","cartitemid","servicetype","serviceprice","serviceId","servicemail"])
const CARTSTORE = CartStore();
const mainStore = MAIN_HHM_STORE()

function DeleteFun(id,key){
    CARTSTORE.DELETECARTITEM(id,key);
}



</script>

<style scoped> 
.cart-item-con {
    width:100%;
    /* height:5rem; */
    /* background-color: aqua; */
    background-color: rgb(248, 248, 248);
    border-radius:10px;
    margin:5px auto;
    padding:15px;
    padding-top:10px;
}
.cart-i-top,.cib {
    display: flex;
    width:100%;
    align-items: start;
    justify-content: space-between;
}
.cit-right {
    line-height:5px;
    font-size:12px;
    color:gray;
    display: flex;

}
.cib {
    align-items: center
}
.cit-left h6 {
    font-size:14px;
}
.cit-right p {
    margin-right:5px;
}
</style>