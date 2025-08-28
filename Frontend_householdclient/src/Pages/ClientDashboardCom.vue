<template >
    <!-- main client dashboard component -->
    <div class="dash-main">
        <ClientheaderCom></ClientheaderCom>
        <MorquesCom offer="First order will get 300₹ cashback!, Payment through upi or netbanking will get 20% offer for Cleaning service"></MorquesCom>
        <ServiceDisplayCom></ServiceDisplayCom>
    </div>
    <!-- -------------------------------------------- -->
</template>

<script setup>
import ClientheaderCom from '@/components/clientheaderCom.vue';
import MorquesCom from '@/components/MorquesCom.vue';
import ServiceDisplayCom from '@/components/ServiceDisplayCom.vue';


</script>

<style scoped></style>