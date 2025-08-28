<template>
    <div class="main-service">
        <div class="container cat-list-btns">

                <div class="cat-items" :id="selectNavFlag.all && 'sel'" @click="NavAnimation('all')">
                    <img src="../assets/menu.png"/>
                    <h6>ALL</h6>
                </div>

                
                <div class="cat-items" v-for="item in getCategoryData" :key="item.id" :id="IdAction(CovertSingle(item.name))"   @click="NavAnimation(CovertSingle(item.name))">
                    <img :src="item.img"/>
                    <h6>{{ item.name }} Service</h6>
                </div>

        </div>
    
        <div class="ser-list-btn">
            <div class="container ser-main-list">
                <div 
                class="ser-items" 
                v-for="item in NavBarDataFilter()" 
                :key="item.id"
                @click="NavigateServicePage(item.name,item.id)"
                
                >
            
                    <img :src="item.img"/>        
                    <h6>{{ item.name }}</h6>
                    <span>{{ item.cat }}</span>
                </div>
            </div>
        </div>
    </div>
</template>

<script setup>

import { MAIN_HHM_STORE } from '@/Store/HHMStore';
import { storeToRefs } from 'pinia';
import {ref} from "vue";
import { useRouter } from 'vue-router';





// init values

const MS = MAIN_HHM_STORE();
const {getCategoryData,getAllServiceItem} = storeToRefs(MS)
const selectNavFlag = ref(CategoryToActionInterface("normal"))
const NavbarName = ref("")
const NavigateRoute = useRouter();






function NavigateServicePage(paramsname,paramsid){
    let value = localStorage.getItem("hhmloc")
    if (value === ""){
        alert("select the location!")
    }else{
        NavigateRoute.push(`/service/${paramsname}/${paramsid}`)
    }
   
}




//methods for handlers

function CovertSingle(value){
    const data = value.split(" ")
    if (data.length > 1){
        let word = ""
        for (let wd of data){
            word += wd;
        }
        return word
    }
    return value
}


function IdAction(name){
    const obj = JSON.parse(JSON.stringify(selectNavFlag.value));
    if (obj[name] === true){
        return 'sel'
    }else{
        return false
    }
}

function NavBarDataFilter(){
    if (getAllServiceItem.value && NavbarName.value !== ''){
        const finaldata = getAllServiceItem.value.filter((value)=>{
            return CovertSingle(value.cat)  === NavbarName.value;
        })
        return finaldata
    }else if (getAllServiceItem.value && NavbarName.value === '') {
        return getAllServiceItem.value;
    }  
    return []             
}

function CategoryToActionInterface(use){
    if (use === "action"){
        if (getCategoryData.value){
            let final = {all:false};
            for (let item of getCategoryData.value){
                final[CovertSingle(item.name)] = false
            }
            return final
        }
        return {}
    }else{
        if (getCategoryData.value){
            let final = {all:true};
            for (let item of getCategoryData.value){
                final[CovertSingle(item.name)] = false
            }
            return final
        }
        return {}   
    }
    
}

function NavAnimation(navId){
    let templateFlag = CategoryToActionInterface("action");
    selectNavFlag.value = templateFlag;
    for (let catitem of Object.keys(templateFlag)){
        let convertString = CovertSingle(catitem);
        if (convertString === navId){
            if (navId !== "all"){
                templateFlag[navId] = true
                selectNavFlag.value = templateFlag
                NavbarName.value = catitem;
            }else{
                selectNavFlag.value = {...templateFlag,all:true};
                NavbarName.value = ""
            }
            
        }
    }
}

</script>

<style scoped>














.main-service {
    margin-top:3rem;
}

.ser-list-btn {
    width:100%;
    padding:10px;
    background-color:rgba(211, 211, 211, 0.242);
}

.cat-list-btns {
    display:flex;
    flex-direction: row;
}

.cat-items {
    width:8rem;
    /* background-color: aqua; */
    margin:10px;
    height:7rem;
    border-radius:10px;
    display: flex;
    align-items: center;
    justify-content: center;
    flex-direction: column;
    cursor: pointer;
}
.ser-items {
    width:9rem;
    background-color:white;
    margin:10px;
    height:9rem;
    border-radius:10px;
    display: flex;
    align-items: center;
    justify-content: center;
    flex-direction: column;
    cursor: pointer;
}

.ser-items:hover {
    box-shadow:0px 0px 10px lightgray;
}
.cat-items:hover {
    border:1px solid rgba(211, 211, 211, 0.638);
    box-shadow:0px 0px 10px rgba(211, 211, 211, 0.467);
}
.cat-items h6 {
    font-size:12px;
    text-align: center;
    margin-top:10px;
}
.ser-items h6 {
    font-size:11px;
    font-weight:400;
    margin-top:20px;
}
.ser-items span {
    font-size:9px;
    color:gray;
}
.cat-items img {
    width:35px;
}
.ser-items img {
    width:40px;
}

.ser-main-list {
    display: flex;
    flex-wrap: wrap;
}


#sel {
    border-bottom:4px solid orange;
}

</style>