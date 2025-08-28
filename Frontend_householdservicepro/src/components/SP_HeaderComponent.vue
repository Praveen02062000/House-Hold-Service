<template>
    <div class="sp-header-com">
        <div class="mb-sp-head"></div>
        <div class="pc-sp-head">
            <div class="container pc-sp-inhead">
                <div class="logo-sp-head">
                    <img class="main-logo" src="../assets/mainlogo2.png" @click="NavigatePage('/service/dashboard')" />
                    <h5>Service Profissional </h5>
                </div>
                <div class="nav-bar-con">
                    <div class="nav-bar-con-inside">
                        <div class="Orders-con" @click="NavigatePage('/sp/order-assigned')">
                            <div class="order-icon"></div>
                            <div class="ordr-title" :id="IdReturn(props.page, 'profile')">
                                <span>Assigned Orders</span>
                            </div>
                        </div>
                        <div class="Orders-con">
                            <div class="order-icon"></div>
                            <div :id="IdReturn(props.page, 'ana')" class="ordr-title down-ex"
                                @click="DownloadExcelData()">
                                <div class="before-down" v-if="!displaydownloadbtn">
                                    <span class="material-symbols-outlined">
                                        file_save
                                    </span>
                                    <span>Download Order Data</span>

                                </div>
                                <div class="after-down" v-else>
                                    <div class="down-load" v-if="downloadFlag && displaydownloadbtn">
                                        <LoaderCom></LoaderCom>
                                    </div>
                                    <div class="link-file" v-if="!downloadFlag && displaydownloadbtn">

                                        <a v-if="filelink.length > 0" :href="filelink" download class="btn btn-primary">
                                            <span class="material-symbols-outlined">
                                                file_save
                                            </span>
                                            Your file ready
                                        </a>
                                        <span v-else>Empty Record</span>
                                    </div>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </div>
</template>
<script setup>
import { useRouter } from "vue-router";
import { defineProps, ref } from "vue";
import axios from "axios";
import { MAIN_HHM_STORE } from "@/Stores/HHMSERVICE";
import LoaderCom from "./LoaderCom.vue";


const router = useRouter();
const props = defineProps(['page'])
const mainstore = MAIN_HHM_STORE();
let displaydownloadbtn = ref(false);
let downloadFlag = ref(false);
let filelink = ref("")




function NavigatePage(url) {
    router.push(url)
}

function DownloadExcelData() {
    displaydownloadbtn.value = true;
    downloadFlag.value = true;
    let mail = mainstore.LoginStatus.details.email
    axios.get("http://localhost:5000/service/download/" + mail).then((res) => {
        if (res.data.status === "good") {
            filelink.value = res.data.excellink
            downloadFlag.value = false
        } else {

            filelink.value = ""
            downloadFlag.value = false
        }
    })
}

function IdReturn(type, action) {
    if (type === "ana" && action === "ana") {
        return 'id_ana';
    } else if (type === "profile" && action === 'profile') {
        return 'id_profile'
    }
    return 'none';
}


</script>
<style scoped>
.down-ex,
.before-down {
    display: flex;
    align-items: center;
    justify-content: center;
}

.link-file a {
    font-size: 13px;
    display: flex;
    align-items: center;
    justify-content: center;
    height: 35px;
}

.down-ex span {
    margin-right: 5px;
}

.sp-header-com {
    width: 100%;
    height: 4rem;
    background-color: rgb(54, 54, 54);
}

.logo-sp-head {
    display: flex;
    align-items: center;
    justify-content: center;
    width: 100px;
}

.logo-sp-head h5 {
    color: rgb(212, 212, 212);
}

.main-logo {
    width: 80px;
}

.pc-sp-head {
    width: 100%;
    height: 4rem;
    display: flex;
    align-items: center
}

.pc-sp-inhead {
    display: flex;
    align-items: center;
    justify-content: space-between;
}

.mb-sp-head {
    display: none;
}

.Orders-con {
    color: rgb(212, 212, 212);
}

.nav-bar-con-inside {
    display: flex;
    width: 90%;
    align-items: center;
}

.nav-bar-con-inside .Orders-con {
    margin: 0px 20px;
    cursor: pointer;
    height: 30px;
}

.nav-bar-con-inside .Orders-con:hover {
    color: rgb(255, 18, 255);
    border-bottom: 2px solid purple;
    transition: 1s;
}

.nav-bar-con {
    display: flex;
    align-items: center;
    width: 40%;
}

#id_ana,
#id_profile {
    color: rgb(255, 18, 255);
    border-bottom: 2px solid purple;
}
</style>