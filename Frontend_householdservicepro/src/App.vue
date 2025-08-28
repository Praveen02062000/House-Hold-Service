<template>
  <div class="main-service-app">
    <RouterView></RouterView>
  </div>
</template>
<style scoped></style>
<script setup>
import { onBeforeMount } from 'vue';
import { MAIN_HHM_STORE } from './Stores/HHMSERVICE';




// main store connection
const mainStore = MAIN_HHM_STORE();
const loginCookie = document.cookie;
// ================================

const ServiceLoginStatus = new Promise((resolve, reject) => {
  mainStore.GETSERVICEDETAILSTATUS(loginCookie).then((res) => {
    if (res === "valid") {
      setTimeout(() => {

        resolve("success")
      }, 1000)
    } else {
      resolve("insuccess")
    }
  }).catch((res) => {
    if (res) {
      reject("insuccess")
    }
  });
})







onBeforeMount(() => {
  // getting all service and assets from backend
  mainStore.GETASSETSDATA()
  mainStore.GETLOCATIONSDATA()
  ServiceLoginStatus.then((res) => {
    if (res === "success") {
      mainStore.GETUSERDETAILS(mainStore.userId);

    }
  })
  // ==========================================
})


</script>