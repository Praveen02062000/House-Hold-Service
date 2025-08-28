<template>
  <div class="app-main">
    <RouterView>

    </RouterView>
  </div>
</template>

<script setup>
import { onBeforeMount } from 'vue';
import { CartStore, MAIN_HHM_STORE } from './Store/HHMStore';
import { useRouter } from "vue-router"





// main store connection
const mainStore = MAIN_HHM_STORE();
const router = useRouter()

// ================================


function CheckLoginStatus() {
  if (document.cookie !== "") {

    let clientlogincheck = mainStore.CHECKCLIENTLOGINSTATUS(document.cookie)
    clientlogincheck.then((res) => {
      if (res === "valid") {
        CartStore().GETCARTDATA(mainStore.ClientLoginStatus.details)
      } else {
        router.push("/")
      }
    })

  } else {
    mainStore.SETTERCLIENTLOGINSTATUS({ status: false, details: null, err: { status: false, message: null } })
  }
}


function SetLocation() {
  let HHMcity = window.localStorage.getItem("hhmloc");
  if (HHMcity === null) {
    localStorage.setItem("hhmloc", "")
  }
}



onBeforeMount(() => {
  // getting all service and assets from backend
  CheckLoginStatus()
  mainStore.GETASSETSDATA().then((res) => {
    if (res === "err") {
      router.push("/err")
    }
  })
  mainStore.GETLOCATIONSDATA()
  SetLocation()

  // ==========================================
})

</script>

<style scoped></style>
