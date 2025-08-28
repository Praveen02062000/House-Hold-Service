<template>
    <div class="aac-con">
        <div class="add-main-con-form ">
            <div class="add-main-con-form-head">
                <h6>Add New Address</h6>
            </div>
            <div class="form-con">
                <div class="form-floating mb-3">
                    <input type="text" v-model="Name"  class="form-control namecon" id="floatingInput" placeholder="Name">
                    <label for="floatingInput">Name</label>
                </div>
                <div class="form-floating mb-3">
                    <input v-model="mobile" type="text" class="form-control" id="floatingInput" placeholder="Phone no">
                    <label for="floatingInput">Phone no</label>
                </div>
                <div class="form-floating mb-3">
                    <input v-model="DoorNo" type="text" class="form-control" id="floatingInput" placeholder="Door no / Apartment no">
                    <label for="floatingInput">Home no / Apartment no</label>
                </div>
                <div class="form-floating mb-3">
                    <input v-model="Street" type="text" class="form-control" id="floatingInput" placeholder="Street name / Area name">
                    <label for="floatingInput">Street name / Area name</label>
                </div>
                <div class="form-floating mb-3">
                    <input v-model="location" type="text" class="form-control" id="floatingInput" placeholder="Address">
                    <label for="floatingInput">Address</label>
                </div>
                <div class="form-floating mb-3">
                    <input v-model="landmark" type="text" class="form-control" id="floatingInput" placeholder="Landmark">
                    <label  for="floatingInput">Landmark</label>
                </div>

                <div class="mb-3 aad-btn">
                    <button class="btn btn-warning" @click="AddAddress()">Add Address</button>
                    <button class="btn btn-danger" @click="CallDisplayFunction()">Cancel</button>
                </div>
            </div>
        </div>
    </div>
</template>
<style scoped>
    .aac-con {
        width:100%;
        height:100vh;
        background-color:rgba(0, 0, 0, 0.434);
        position: absolute;
        top:0;
        display:flex;
        align-items: center;
        justify-content: center;
      

    }
    .add-main-con-form {
        width:30%;
        padding-bottom:2rem;
        background-color: white;
        border-radius:10px;
        box-shadow:0px 0px 10px rgba(0, 0, 0, 0.313);

    }
    .add-main-con-form-head {
        border-top-left-radius:10px;
        border-top-right-radius:10px;
        width:100%;
        height:4rem;
        display: flex;
        align-items: center;
        padding-left:20px;
        background-color:rgb(56, 37, 0);
        color:white;
    }
    .form-con {
        width:90%;
        margin:2rem auto;
    }
    .aad-btn button {
        margin-right:10px;
    }
</style>
<script setup>
import { defineEmits,onMounted, ref } from 'vue';
import { MAIN_HHM_STORE } from '@/Store/HHMStore';

// AddressInsert(db=DB,clientid=cad.mail,name=cad.name,mobile=cad.mobile,doorno=cad.dn,street=cad.street,city=cad.city,landmark=cad.lm,location=cad.loc)




const emits = defineEmits(["AACFFlag"]);
const mainstore = MAIN_HHM_STORE()
let Name = ref("");
let mobile = ref("");
let DoorNo = ref("");
let Street = ref("");
let landmark = ref("");
let location = ref("");


function AddAddress(){
    if (Name.value && mobile.value && DoorNo.value && Street.value && landmark.value && location.value){
        let value = localStorage.getItem("hhmloc")
        if (value === ""){
            alert("Select the Location!")
        }
        else{
            let addressdata = {mail:mainstore.ClientLoginStatus.details,name:Name.value,mobile:mobile.value,dn:DoorNo.value,street:Street.value,city:value,lm:landmark.value,loc:location.value}
            mainstore.CLIENTADDRESSAPPEND(addressdata).then(()=>{
                 Name.value = "";
                 mobile.value = "";
                 DoorNo.value = "";
                 Street.value = "";
                 landmark.value = "";
                 location.value = "";
            })
        }
        
        
    }
}

onMounted(()=>{
    document.querySelector(".namecon").focus();
})

function CallDisplayFunction(){
    emits("AACFFlag")
}


</script>