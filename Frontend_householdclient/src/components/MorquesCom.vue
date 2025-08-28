<template>
    <div id="text-offer">
        <marquee>{{ props.offer }}</marquee>
    </div>
    
</template>

<script setup>
import { defineProps } from 'vue'; 

const props = defineProps(['offer'])
</script>

<style scoped>
#text-offer {
    width:100%;
    height:2rem;
    background-color:orange;
    display: flex;
    align-items: center;
    color:white;
    font-weight:600;
}
</style>