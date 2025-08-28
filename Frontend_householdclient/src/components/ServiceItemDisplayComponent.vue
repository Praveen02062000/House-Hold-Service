<template>
    <div class="service-item">
       <div class="ser-top">
            <div class="ser-img-con">
                <img :src="ImageFilterService()" id="ser-img"/>
            </div>
            <div class="ser-details">
                <h6>{{ props.name }}</h6>
                <h6 class="mail">Email {{ props.mail }}</h6>
                <h6 class="mobile">Mobile {{ props.mobile }}</h6>
                <div class="mini-det">
                    <p>Price : {{ props.price }}$</p>
                    <p>Experiance : {{ props.expri }} Years</p>
                </div>
                <div class="ser-add-btn">
                    <button class="btn btn-warning" @click="AddCart()">Add Service Cart</button>
                </div>
            </div>
       </div>
       
       
    </div>
</template>
<script setup>
import { defineProps } from 'vue';
import { MAIN_HHM_STORE,CartStore } from '@/Store/HHMStore';
import { useRouter } from 'vue-router';


let props = defineProps(["mail","serviceID","mobile","name","price","expri","servicetype","sp_id"]);
const mainstore = MAIN_HHM_STORE();
const cartstore = CartStore()
const Navigator = useRouter()



function ImageFilterService(){
    let Sd = mainstore.getAllServiceItem;
    let serviceID = Number(props.serviceID);
    
    let ImageSrc = "";

    for (let i=0;i<Sd.length;i++){
        if (Sd[i].id === serviceID){
            ImageSrc = Sd[i].img;
            break;
        }
    }
    return ImageSrc; 
}


function AddCart(){
    if (mainstore.ClientLoginStatus.status){
        const cartData = {
            id:new Date().getTime(),
            servicemail:props.mail,
            servicetype:props.servicetype,
            servicename:props.name,
            serviceprice:props.price,
            serviceId:props.serviceID,
            spid:props.sp_id
        }
        cartstore.INSERTCARTDATA(mainstore.ClientLoginStatus.details,cartData)
    }else {
        Navigator.push("/client/login")
    }
    
}





</script>
<style scoped>
.service-item {
    width:100%;
    border-radius:5px;
    padding:10px;
    height:11rem;
    border:1px solid rgba(255, 255, 255, 0.665);
    background-color:rgb(251, 251, 251);
    margin:5px;
    display: flex;
    align-items: center;
    justify-content: space-between;
}
.service-item:hover {
    box-shadow:0px 0px 10px rgb(227, 227, 227);
    background-color: white;
    cursor: default;
}
.ser-top {
    display: flex;
    align-items: center;
    justify-content: space-between;
    width:100%;

}
.ser-details {
    margin-left:30px;
}
.ser-img-con {
    display: flex;
    align-items: center;
    justify-content: center;
    height:100%;
    /* background-color: aqua; */
}
.ser-top img {
    width:100px;
}
.mini-det {
    display: flex;
    align-items: center;
}
.mini-det p {
    margin-right:10px;
    color:rgb(11, 11, 11);
    font-weight:600;
}
.mail,.mobile {
    font-size:13px;
    color:gray;
}
</style>