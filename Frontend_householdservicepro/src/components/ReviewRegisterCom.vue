<script setup>
import { defineProps,ref,defineEmits } from 'vue';
import LoginHeader from './LoginHeader.vue';
import { useRouter } from 'vue-router';
import axios from 'axios';

const props = defineProps([
    "name",
    "email",
    "mobile",
    "exper(year)",
    "price",
    "address",
    "state",
    "city",
    "password",
    "serviceCat",
    "serviceItem",
]);
const emit = defineEmits(["close"])
const URL = ref("http://localhost:5000/servicepro/createaccount/")
const ErrFlag = ref(false)
const route = useRouter();





function Setdata(){
    const obj = {}
    for (let item of Object.keys(props)){
        obj[item] = props[item]
    }
    return obj
}


function NavigateLogin(){
    route.push("/service/login")
}


function CloseReview(){
    emit('close');
}

async function CreatingAccountServiceProf(){
    try {
        let Servicedata = Setdata();
        const res = await(await axios.post(URL.value,Servicedata)).status
        if (res !== 200){
            ErrFlag.value = true;
        }else{
            ErrFlag.value = false;
            NavigateLogin()
        }
    }catch(Err){
        ErrFlag.value = true;
    }
    
}

function Closealert(){
    ErrFlag.value = false;
}


</script>
<template>
    <div class="review-con">
        <div class="alert alert-danger alert-danger-con" v-if="ErrFlag">
            <span >Somthing went wrong</span>
            <span class="material-symbols-outlined" @click="Closealert" style="cursor: pointer;">
                close
            </span>
        </div>
        <LoginHeader ></LoginHeader>
        <div class="container form-review-con">
            <div class="title">
                <h4>Service professional details</h4>
            </div>
            <table class="table table-light table-striped">
                <tbody>
                    <tr v-for="value in Object.keys(props)" :key="value">
                        <td>{{ value.toUpperCase()}}</td>
                        <td>{{ props[value] }}</td>
                    </tr>
                </tbody>
            </table>
            <div class="res-btn">
                <div class="cancel-btn">
                    <button @click="CloseReview" class="btn btn-outline-success">Cancel</button>
                </div>
                <div class="submit-btn">
                    <button @click="CreatingAccountServiceProf" class="btn btn-success">Submit</button>
                </div>
            </div>
        </div>
    </div>
</template>


<style scoped>
.review-con {
    /* background-color: aqua; */
    width:100%;
    height:90%;
    position: absolute;
    display: flex;
    align-items: center;
    flex-direction: column;
}
.form-review-con {
    height:95%;
    display: flex;
    align-items: center;
    justify-content:center;
    flex-direction: column;
    /* background-color: aqua; */
}
table {
    width:100%;
}
table tr {
    width:100%;
    height:55px;
}
table tr td {
    width:50%;
    font-weight:600;
    padding-left:10px;
}

.res-btn {
    display: flex;
    align-items: center;
    justify-content: space-between;
    width:100%;
}

.alert-danger-con {
    position: absolute;
    display: flex;
    align-items: center;
    justify-content: space-between;
    width:90%;
}

</style>