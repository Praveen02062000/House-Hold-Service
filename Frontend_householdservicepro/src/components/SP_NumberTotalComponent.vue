<template>
    <div class="number-con">
        <div class="number-icon">
            <img :src="props.imglogo" />
        </div>
        <div class="number-title">
            <h4>{{ props.titlecom }}</h4>
            <h5>{{ props.count }}</h5>
        </div>
        <div class="number-view-btn">
            <div class="num-view-btn-btn">
                <a @click="navigate(props.navi)" class="btn btn-outline-light">View more</a>
            </div>
        </div>
    </div>
</template>
<script setup>
import { defineProps } from 'vue';
import { useRouter } from 'vue-router';

const props = defineProps(["imglogo", "titlecom", "count", "navi"])
const route = useRouter();


function navigate(action) {
    if (action === "orders") {
        route.push("/sp/order-assigned");
    }
}

</script>
<style scoped>
.number-view-btn {
    display: none;
    position: absolute;
    background-color: rgba(0, 0, 0, 0.896);
    width: 100%;
    height: 100%;
    border-radius: 20px;
}

.num-view-btn-btn {
    display: flex;
    align-items: center;
    justify-content: center;
    width: 100%;
    height: 100%;
}

.num-view-btn-btn a:hover {
    background-color: rgb(250, 0, 250);
}

.number-con {
    width: 20rem;
    padding: 10px 20px;
    flex-direction: column;
    display: flex;
    align-items: center;
    justify-content: center;
    background-color: transparent;
    border: 1px solid lightgray;
    border-radius: 20px;
    margin: 10px;
    position: relative;
}

.number-con:hover {
    border-style: none;
    border: 1px solid rgba(255, 28, 232, 0.856);
    box-shadow: 0px 0px 10px rgba(255, 28, 232, 0.856);
}

.number-con:hover .number-view-btn {
    display: block;
}

.number-icon {
    margin-top: 1rem
}

.number-icon img {
    width: 50px;
}

.number-title {
    display: flex;
    align-items: center;
    justify-content: center;
    flex-direction: column;
    color: rgb(212, 212, 212);
    margin: 10px;
}

.number-title h4 {
    font-size: 17px;

}

.number-title h5 {
    font-size: 16px;
}
</style>