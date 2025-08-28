<template>
    <div class="anal-con">
        <SP_HeaderComponent page="ana"></SP_HeaderComponent>
        <div class="ana-head">
            <h4>Analytics Dashboard</h4>
            <button class="btn btn-primary po-btn" @click="PrintOutSP_Ana()">
                <span class="material-symbols-outlined">
                    print
                </span>
                Printout</button>
        </div>
        <div class="ana-body">
            <div class="ana-bd-side">
                <div class="data-type">
                    <div class="all-data">

                    </div>
                </div>
            </div>
            <div class="ana-bd-main">

            </div>
        </div>
    </div>
</template>






<style scoped>
.ana-body {
    width: 80%;
    height: 80%;
    background-color: rgba(0, 138, 138, 0.048);
    margin: 10px auto;
    border-radius: 20px;
}

.anal-con {
    width: 100%;
    height: 100vh;
    background-color: rgb(26, 26, 26);
}

.ana-head {
    color: white;
    display: flex;
    align-items: center;
    justify-content: space-between;
    width: 80%;
    margin: 2rem auto;
}

.po-btn {
    display: flex;
    flex-direction: row;
    align-items: center;
}

.po-btn span {
    font-size: 18px;
    margin-right: 5px;
}
</style>










<script setup>
import SP_HeaderComponent from '@/components/SP_HeaderComponent.vue';


function PrintOutSP_Ana() {
    window.print()
}

</script>