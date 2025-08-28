<template>
    <div class="header">
        <div class="login-logo" @click="NavigateHome()">
            <img class="login-logo-img" src="../assets/mainlogo2.png" />
        </div>
        
    </div>
</template>
<script setup>

import { useRouter } from 'vue-router';

let NaviagteRouter = useRouter()


function NavigateHome(){
    NaviagteRouter.push('/')
}



</script>
<style scoped>
.header img {
    width: 80px;
}

.header {
    width: 100%;
    height: 4rem;
    display: flex;
    align-items: center;
    justify-content: space-between;
    position: absolute;
    top:0;
    /* border-bottom:1px solid rgba(0, 71, 54, 0.108); */
}
</style>