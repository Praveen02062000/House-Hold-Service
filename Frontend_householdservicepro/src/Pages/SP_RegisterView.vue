<template>
    <div class="main-admin-reg">
        <div class="ad-reg-screen" v-if="!ReviewsdisplayFlag">
            <div class="container add-frame" >
                <div  class="container add-frame-inside" >
                    <LoginHeader></LoginHeader>
                    <div class="af-II">
                        <div class="left-add-frame">
                            <div class="title">
                                <h2>Create a HouseHold <br>Service Account</h2>
                            </div>
                            <div class="sub-title" v-if="formaction.init">
                                <span>Enter your email & name.</span>
                            </div>
                            <div class="sub-title" v-if="formaction.personal">
                                <span>Enter your mobile & address.</span>
                            </div>
                            <div class="sub-title" v-if="formaction.profile">
                                <span>Select your service/category &<br> location</span>
                                
                            </div>
                            <div class="sub-title" v-if="formaction.exper">
                                <span>Select your Experiance & Price</span>   
                            </div>
                            <div class="sub-title" v-if="formaction.final">
                                <span>Create new password</span>   
                            </div>
                        </div>
                        <div class="right-add-frame">
                            <div class="email-name" v-if="formaction.init">
                                <div class="form-floating mb-3">
                                    <input type="email" :style="emailnameErr.email ? 'border:1px solid red':''"  v-model="EmailValue" class="form-control" id="floatingInput" placeholder="name@example.com">
                                    <label for="floatingInput">Email address</label>
                                </div>
                                <div class="form-floating">
                                    <input type="text" :style="emailnameErr.name ? 'border:1px solid red':''"  v-model="NameValue" class="form-control" id="floatingPassword" placeholder="Name">
                                    <label for="floatingPassword">Name</label>
                                </div>
                            </div>
                            <div class="phone-address" v-if="formaction.personal">
                                <div class="form-floating mb-3">
                                    <input 
                                    type="text" 
                                    v-model="MobileNoValue" 
                                    class="form-control" 
                                    id="floatingInput" 
                                    placeholder="Mobile"
                                    @change="OnChangeMobileValidate($event)"
                                    :style="mobileerr ? 'border:1px solid red;' : ''"
                                    >
                                    <label for="floatingInput">Mobile</label>
                                </div>
                                <div class="form-floating">
                                    <textarea 
                                    type="text" 
                                    class="form-control" 
                                    id="floatingPassword" 
                                    placeholder="Address"
                                    v-model="AddressValue"
                                    :style="Addresserr ? 'border:1px solid red;' : ''"
                                    > </textarea>
                                    <label for="floatingPassword">Address</label>
                                </div>
                            </div>
                            <div class="select-loc" v-if="formaction.profile">
                                <select 
                                class="form-select" 
                                @change="OnChangeService" 
                                aria-label="Default select example"
                                v-model="Servicecategory" 
                                >
                                    <option selected disabled>{{ Servicecategory }}</option>
                                    <option 
                                    v-for="category in getCategoryData" 
                                    :value="category.name"  
                                    :key="category.id"
                                    >
                                        {{ category.name }}
                                    </option>
                                </select>
                                <select 
                                class="form-select" 
                                aria-label="Default select example"
                                v-model="ServiceItem"
                                >
                                    <option v-if="servicesData === null" selected disabled>Select your Service</option>
                                    <option 
                                    v-else v-for="service in servicesData" 
                                    :key="service.id" 
                                    :value="service.name"
                                    >
                                        {{ service.name.toLowerCase() }}
                                    </option>
                                </select> 
                                <select class="form-select" aria-label="Default select example" v-model="StateForState" @change="OnChangeState">
                                    <option selected disabled>Select your State</option>
                                    <option  
                                    v-for="state in Object.keys(getLocation)" 
                                    :value="state" 
                                    :key="Object.keys(getLocation).indexOf(state)"
                                    >
                                        {{ state }}
                                    </option>
                                </select>
                                <select class="form-select" aria-label="Default select example" v-model="StateForCity">
                                    <option v-if="citydata === null" selected disabled>Select your City</option>
                                    <option 
                                    v-else v-for="city in citydata" 
                                    :value="city" 
                                    :key="citydata.indexOf(city)"
                                    >
                                        {{ city }}
                                    </option>
                                </select>
                                <label v-if="selecterr" class="select-err" style="color:red;">Select all fields</label>
                            </div>
                            <div class="exper-price" v-if="formaction.exper">
                                <div class="exper-range">
                                    <label for="customRange1" class="form-label">Service Experiance</label>
                                    <input 
                                    type="range" 
                                    min="0" 
                                    v-model="ExperianceValue" 
                                    max="40" 
                                    class="form-range" 
                                    id="customRange1"
                                    >
                                    <label v-if="ExperianceValue !== null">Selected Experiance :  {{ExperianceValue}} years</label>
                                </div>
                                <div class="exper-range">
                                    <label for="customRange1" class="form-label">Charge Fee</label>
                                    <input 
                                    type="range" 
                                    min="200" 
                                    max="200000" 
                                    class="form-range" 
                                    id="customRange1"
                                    v-model="PriceValue"
                                    >
                                    <label v-if="PriceValue !== null">Selected Price :  {{PriceValue}} ₹</label>
                                </div>
                            </div>
                            <div class="password-con" v-if="formaction.final">
                                <div class="form-floating">
                                    <input  
                                    :type="ShowPassword()" 
                                    v-model="passwordValue"
                                     @change="CheckPasswordValue()" 
                                     :style="passworderr ? 'border:1px solid red;':''" 
                                     class="form-control" 
                                     id="floatingPassword" 
                                     placeholder="Password">
                                    <label for="floatingPassword">Password</label>
                                </div>
                                <div class="form-floating">
                                    <input 
                                    :type="ShowPassword()" 
                                    class="form-control" 
                                    id="floatingPassword" 
                                    placeholder="Confrim Password"
                                    v-model="confrimpasswordValue"
                                    @change="ConfrimPasswordCheck()"
                                    :style="confrimpassworderr ? 'border:1px solid red;':''" 
                                    >
                                    <label for="floatingPassword">Confrim Password</label>
                                </div>
                                <div class="form-check">
                                    <input v-model="PasswordViewFlag" @change="()=>{console.log(PasswordViewFlag);
                                    }" class="form-check-input" type="checkbox" value="" id="flexCheckDefault">
                                    <label class="form-check-label" for="flexCheckDefault">
                                        show password
                                    </label>
                                </div>

                            </div>
                        </div>
                    </div>
                    <div class="form-action-btn">
                        <div class="left-form-con">
                            <button @click="loginPage()" class="btn btn-outline-success">Cancel</button>
                        </div>
                        <div class="right-form-con">
                            <button class="btn btn-outline-success" :disabled="backBtnDisableFlag.valueOf()" @click="FromActionSetterBack">Back</button>
                            <button v-if="countAction < 4" class="btn btn-outline-success" @click="FromActionSetter">Next</button>
                            <button v-if="countAction === 4" class="btn btn-outline-success" @click="ReviewNavigate">Review</button>
                        </div>
                    </div>
                </div>  
            </div>
           
        </div>
        <div v-if="ReviewsdisplayFlag">
                <ReviewRegisterCom 
                    :name="NameValue"
                    :email="EmailValue"
                    :mobile="MobileNoValue"
                    :exper(year)="ExperianceValue"
                    :price="PriceValue"
                    :address="AddressValue"
                    :state="StateForState"
                    :city="StateForCity"
                    :password="passwordValue"
                    :serviceCat="Servicecategory"
                    :serviceItem="ServiceItem"

                    @close="ReviewClose"
                />
        </div>
    </div>
</template>





<script setup>
import LoginHeader from "@/components/LoginHeader.vue";
import { MAIN_HHM_STORE } from "@/Stores/HHMSERVICE";
import { Object } from "core-js";
import {storeToRefs} from "pinia";
import { useRouter } from "vue-router";
import { ref} from "vue";
import ReviewRegisterCom from "@/components/ReviewRegisterCom.vue";


const route = useRouter()

const formaction = ref({init:true,personal:false,profile:false,exper:false,final:false})
const countAction = ref(0);
const backBtnDisableFlag = ref(true);
const ReviewsdisplayFlag = ref(false);
// username and email id variable and data store;
let EmailValue = ref("");
let NameValue = ref("");
let emailnameErr = ref({email:false,name:false});


let MobileNoValue = ref("");
let AddressValue = ref("");
let mobileerr = ref(false);
let Addresserr = ref(false);
// ------------------------------------------------------------------
// location and service data details & variable
const StateForState = ref("Select your State");
const Servicecategory = ref("Select your Service Category");
const StateForCity = ref("Select your City");
const ServiceItem = ref("Select your Service");
const citydata = ref(null);
const servicesData = ref(null);
const selecterr = ref(false);
// ---------------------------------------------------------------------
// experiance and price details and variable 
const ExperianceValue = ref(null);
const PriceValue = ref(null);
// ---------------------------------------------------------------------
// password and checkbox details and variables;
const PasswordViewFlag = ref(null);
const passworderr = ref(false);
const confrimpassworderr = ref(false);
const passwordValue = ref("");
const confrimpasswordValue = ref("");


// --------------------------------------------------------------------
const mainstore = MAIN_HHM_STORE();
const {getLocation,getCategoryData,getAllServiceItem} = storeToRefs(mainstore);

function loginPage(){
    route.back()
}

function ReviewNavigate(){
    ReviewsdisplayFlag.value = true;
}

function ReviewClose(){
    ReviewsdisplayFlag.value = false;
}

function LocationAndService(){
    let state = "Select your State";
    let category = "Select your Service Category";
    let City = "Select your City";
    let ServiceItem = "Select your Service";
    if (StateForState.value ===  state && Servicecategory.value === category && StateForCity.value === City && ServiceItem.valueOf() === ServiceItem){
        selecterr.value = true;
        return false
    }
    selecterr.value = false;
    return true
}


function ShowPassword(){
    if (PasswordViewFlag.value === null || PasswordViewFlag.value === false ){
        return "password";
    }else{
        return "text";
    }
}

function userEmailAndNameValidate(){
    if (EmailValue.value.length === 0 && NameValue.value.length === 0){
        emailnameErr.value = {email:true,name:true};
        return false
    }else if (EmailValue.value.length === 0 && NameValue.value.length !== 0){
        emailnameErr.value = {email:false,name:true};
        return false

    }else if (EmailValue.value.length !==0 && NameValue.value.length ===0){
        emailnameErr.value = {email:false,name:true};
        return false
    }
    emailnameErr.value = {email:false,name:false};
    return true;

}

function OnChangeMobileValidate(event){
    let aplhaSymbol = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ~`!@#$%^&*()_+-={}[]:;\"''|<>,.?/|€".split("");
    let mobilevalue = event.target.value;
    let flag = false
    if (mobilevalue.length === 10){
        for (let i=0;i<aplhaSymbol.length;i++){
        for (let j=0;j<mobilevalue.length;j++){
            if (mobilevalue[j] === aplhaSymbol[i]){
                flag = true;
                break;
            }
        }
        }
        if (flag){
            mobileerr.value = true;
            return 
        }
        mobileerr.value = false;
        return 
    }else{
        mobileerr.value = true;
        return 
    }
}

function MobileAddressValidate(){
    if (!MobileNoValue.value && !AddressValue.value){
        mobileerr.value = true;
        Addresserr.value = true
        return false;     
    }else if(!MobileNoValue.value && AddressValue.value){
        mobileerr.value = true;
        Addresserr.value = false;
        return false;
    }else if (!AddressValue.value && mobileerr.value){
        mobileerr.value = true;
        Addresserr.value = true
        return false; 
    }else if (!AddressValue.value && MobileNoValue.value){
        mobileerr.value = false;
        Addresserr.value = true;
        return false;
    } else if (AddressValue.value && MobileNoValue.value && !mobileerr.value){
        mobileerr.value = false;
        Addresserr.value = false;
        return true; 
    }
    
}


function FromActionSetterBack(){
    let template = {init:false,personal:false,profile:false,exper:false,final:false}
    switch (countAction.value){
        case 1:
            formaction.value = {...template,init:true};
            countAction.value = 0;
            backBtnDisableFlag.value = true;
            break;
        case 2:
            formaction.value = {...template,personal:true};
            countAction.value -= 1;
            backBtnDisableFlag.value = false;
            break;
        case 3:
            formaction.value = {...template,profile:true};
            countAction.value -= 1;
            backBtnDisableFlag.value = false;
            break;
        case 4:
            formaction.value = {...template,exper:true};
            countAction.value -= 1;
            backBtnDisableFlag.value = false;
            break;

    }
}

function FromActionSetter(){
    let template = {init:false,personal:false,profile:false,exper:false,final:false}
    switch (countAction.value){
        case 0:
            if (userEmailAndNameValidate()){
                formaction.value = {...template,personal:true};
                countAction.value = countAction.value+1;
                backBtnDisableFlag.value = false;
            }
            break;
        case 1:
            if(MobileAddressValidate() && !mobileerr.value){
                formaction.value = {...template,profile:true};
                countAction.value = countAction.value+1;
                backBtnDisableFlag.value = false;
               
            }
            break;
            
        case 2:
            if (LocationAndService()){
                formaction.value = {...template,exper:true};
                countAction.value = countAction.value+1;
                backBtnDisableFlag.value = false;
            }
            
            break;
        case 3:
            formaction.value = {...template,final:true};
            countAction.value = countAction.value+1;
            backBtnDisableFlag.value = false;
            break;

    }
}

function OnChangeState(){
    let Statevalue = StateForState.value;
    if (Statevalue){
        let filterData = getLocation.value[Statevalue];
        citydata.value = filterData;  
    }
}


function OnChangeService(){
    let servicecat = Servicecategory.value;
    if (servicecat) {
        let filterservice = getAllServiceItem.value.filter((value)=>{
            return servicecat === value.cat
        })

        servicesData.value = filterservice;
    }
}


function CheckPasswordValue(){
    if (passwordValue.value.length > 7){
        passworderr.value = false;
        return;
    }
    passworderr.value = true;
    return;
}


function ConfrimPasswordCheck(){
    if (passwordValue.value !== confrimpasswordValue.value){
        passworderr.value = true;
        confrimpassworderr.value = true;
        return;
    }
    passworderr.value = false;
    confrimpassworderr.value = false;
    return;
}












</script>

<style scoped>

@media only screen and (min-width:290px) and (max-width:700px) {
    .af-II {
        display: flex;
        flex-direction: column;
        align-items: center
    }
    .af-II .left-add-frame,.right-add-frame {
        width:100%;
    }
    .add-frame {
        height:100vh;
    }
    .add-frame-inside {
        height:100vh;
    }
    
}

.select-err {
    position: relative;
    left:.5rem;
    font-size:12px
}

.exper-price  div ,.password-con div{
    margin:20px 0px;
}


.select-loc select {
    margin:10px;
}
.main-admin-reg {
    width:100%;
    height:100%;
}

.af-II {
    display: flex;
    flex-wrap: wrap;
    flex-direction: row;
    margin:2rem 0px;
}

.af-II .left-add-frame,.right-add-frame {
    width:50%;
}

.add-frame {
    background-color: rgb(255, 255, 255);
    padding:25px 20px;
    border-radius:20px;
    /* border:1px solid lightblue; */
    box-shadow:0px 0px 10px rgba(211, 211, 211, 0.506);
    display: flex;
    align-items: center;
    justify-content: center;

}

.ad-reg-screen {
    width:100%;
    height:100%;
    position: absolute;
    display: flex;
    align-items: center;
    justify-content: center;
    top:0;
    background-color:rgb(247, 255, 253);
}

.form-action-btn {
    width:100%;
    height:3rem;
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin-top:2rem;
}
.right-form-con button {
   margin-left:5px;
}
</style>