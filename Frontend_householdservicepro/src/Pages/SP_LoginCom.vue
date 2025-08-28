<template>
    <div class="admin-login">
        <LoginHeader></LoginHeader>
        <div class="container main-login-frame">
            <div class="login-img" >
                <img src="../assets/login-bg.png"/>
            </div>
            <div class="ad-log-form">
                <div class="form-title">
                    <h3>Service Professional Login</h3>
                </div>
                <div class="form-floating">
                    <input 
                        type="text" 
                        v-model="username" 
                        class="form-control" 
                        id="floatingPassword1" 
                        placeholder="Email or Username"
                        :style="FieldErr.user ? 'border:1px solid red;' : ''"
                    >
                    <label for="floatingPassword1">Email or Username</label>
                </div>
                <div class="form-floating">
                    <input 
                        :type="PasswordViewHandle()" 
                        v-model="password" 
                        class="form-control" 
                        id="floatingPassword" 
                        placeholder="Password"
                        :style="FieldErr.pass ? 'border:1px solid red;' : ''"
                    >
                    <label for="floatingPassword">Password</label>
                </div>
                <div class="form-show-new">
                    <div class="form-check">
                        <input class="form-check-input" v-model="passwordviewFlag" type="checkbox" value="" id="flexCheckDefault">
                        <label class="form-check-label" for="flexCheckDefault">
                            Show password
                        </label>
                    </div>
                    <div class="form-check create-acc">
                        <RouterLink to="/service/register" class="form-check-label">
                            create new account
                        </RouterLink>
                    </div>
                </div>
                <div class="login-btn">
                    <button @click="LoginAction()" class="btn btn-outline-success">login</button>
                </div>
            </div>
        </div>
    </div>
</template>

<script setup>
import LoginHeader from '@/components/LoginHeader.vue';
import { useRouter } from 'vue-router';
import { MAIN_HHM_STORE } from '@/Stores/HHMSERVICE';
import axios from 'axios';
import {ref} from "vue";




const username = ref("");
const password = ref("");
const FieldErr = ref({user:false,pass:false});
const passwordviewFlag = ref("");
const NavigateRouter = useRouter()
const mainStore = MAIN_HHM_STORE()



function PasswordViewHandle(){
    if (passwordviewFlag.value === "" || passwordviewFlag.value === false){
        return 'password';
    }
    return 'text'
}




function LoginFormValidate(){
    if (username.value && password.value){
        FieldErr.value = {user:false,pass:false};
        return true;
    }else if (username.value && !password.value){
        FieldErr.value = {user:false,pass:true};
        return false;
    }else if (!username.value && password.value){
        FieldErr.value = {user:true,pass:false};
        return false;
    }
    else{
        FieldErr.value = {user:true,pass:true};
        return false;
    }
}




async function LoginAction(){
    if (LoginFormValidate()){
        const reps = await(await axios.post("http://localhost:5000/servicepro/login/",{email:username.value,password:password.value})).data
        if (reps) {
                if (reps.status === "invaild cerintails") {
                    mainStore.SETLOGINSTATUS({ status: true, details: null, err: { status: true, message: reps.status } });
                }
                else if (reps.status === "good") {
                    mainStore.SETLOGINSTATUS({ status: false, details: reps.userdata, err: { status: false, message: null } });
                    let userId = reps.userdata.email;
                    document.cookie = `HHMSERVICELOGINTOKEN=${reps.token}userID${userId}`;
                    NavigateRouter.push("/service/dashboard")
                }
            }
    }else{
        FieldErr.value = {user:true,pass:true}
    }
}



</script>

<style scoped>

.login-btn {
    margin-top:30px;
    display: flex;
    align-items: center;
    width:100%;
    justify-content: center;
}
.login-btn button {
    width:90%;
    font-weight:600;
}

.form-show-new {
    display:flex;
    align-items: center;
    width:100%;
    justify-content: space-between;
    margin:15px 0px;
}

.form-show-new label,a {
    font-size:13px;
}

.create-acc {
    display: flex;
    align-items: center;
    justify-content: center;
}

.ad-log-form {
    width:25rem;
    margin-top:2rem;
}

.ad-log-form h3 {
    font-size:22px;
    text-align: center;
    margin-bottom:30px;
}
.form-floating {
    margin-top:10px;
}

.main-login-frame {
    display: flex;
    align-items: center;
    justify-content: center;
    margin-top:3rem;
    flex-direction: column;
}
.main-login-frame img {
    width:350px;
}
</style>