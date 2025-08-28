<template>
    <div class="review-form">
        <div class="form-floating">
            <textarea v-model="commentvalue" class="form-control" placeholder="Leave a comment here"
                id="floatingTextarea2" style="height: 100px"></textarea>
            <label for="floatingTextarea2">Reviews </label>
        </div>
        <div class="rating-form">
            <div class="rating-con">
                <label for="customRange3" class="form-label">Ratings {{ ratingvalue }}</label>
                <input v-model="ratingvalue" type="range" class="form-range" min="0" max="5" step="1" id="customRange3">
            </div>
            <button class="btn btn-warning" @click="ReviewSubmit(props.orderid)">Submit</button>
        </div>
        <p>Service Reply : {{ props.reply }}</p>
    </div>
</template>
<script setup>

import { ref, defineProps } from "vue";
import axios from "axios";



const props = defineProps(["orderid", "reply", "review", "rating"]);
let commentvalue = ref(props.review === null ? "" : props.review)
let ratingvalue = ref(props.rating === null ? 0 : props.rating);


async function ReviewSubmit(id) {
    const data = { review: commentvalue.value, rating: ratingvalue.value };
    axios.post(`http://localhost:5000/order/client/review/${id}`, data).then((res) => {
        if (res.data === "review inserted") {
            console.log("submit")
        } else {
            console.log("not submited")
        }
    }).catch(err => {
        console.log(err.message)
    })
}




</script>


<style scoped>
.rating-form {
    display: flex;
    align-items: center;
    justify-content: space-between;
}
</style>